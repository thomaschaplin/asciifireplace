#!/usr/bin/env python3
"""
asciifarm — an ASCII terminal farm animation.

Inspired by asciiquarium (https://github.com/cmatsuoka/asciiquarium).
Run with: python asciifarm.py
Exit with: q or Ctrl+C
"""

import curses
import random
import time
import sys

from sprites import (
    SUN, CLOUD_1, CLOUD_2, CLOUD_3, BARN, HAY_BALE, TREE, BIRD,
    SPAWN_POOL,
)

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

FPS = 10
FRAME_DELAY = 1.0 / FPS
MAX_ENTITIES = 12
MIN_SPAWN_INTERVAL = 1.5
MAX_SPAWN_INTERVAL = 4.0
GROUND_FRACTION = 0.25   # bottom 25% of screen is the ground band
MIN_COLS = 80
MIN_ROWS = 24
# Minimum horizontal gap between two entities moving the same direction
SAME_DIR_GAP = 12

# Color key → (fg, bg)  bg=-1 means terminal default (transparent)
COLOR_DEFS = {
    "SUN":     (curses.COLOR_YELLOW,  -1),
    "CLOUD":   (curses.COLOR_WHITE,   -1),
    "BARN":    (curses.COLOR_RED,     -1),
    "HAY":     (curses.COLOR_YELLOW,  -1),
    "TREE":    (curses.COLOR_GREEN,   -1),
    "BIRD":    (curses.COLOR_WHITE,   -1),
    "PIG":     (curses.COLOR_MAGENTA, -1),
    "COW":     (curses.COLOR_WHITE,   -1),
    "HORSE":   (curses.COLOR_YELLOW,  -1),
    "DONKEY":  (curses.COLOR_WHITE,   -1),
    "SHEEP":   (curses.COLOR_WHITE,   -1),
    "DUCK":    (curses.COLOR_YELLOW,  -1),
    "CHICKEN": (curses.COLOR_YELLOW,  -1),
    "GOAT":    (curses.COLOR_WHITE,   -1),
    "RABBIT":  (curses.COLOR_WHITE,   -1),
    "TRACTOR": (curses.COLOR_YELLOW,  -1),
    "FARMER":  (curses.COLOR_CYAN,    -1),
    "FENCE":   (curses.COLOR_YELLOW,  -1),
    "GRASS":   (curses.COLOR_GREEN,   -1),
}

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _sprite_dims(frame: str):
    """Return (width, height) of an ASCII art frame string."""
    lines = frame.split("\n")
    return max(len(l) for l in lines), len(lines)


def _weighted_choice(pool):
    """Pick a random sprite definition from (sprite_def, weight) pool."""
    total = sum(w for _, w in pool)
    r = random.uniform(0, total)
    cumulative = 0
    for sprite_def, w in pool:
        cumulative += w
        if r <= cumulative:
            return sprite_def
    return pool[-1][0]


def _draw_sprite(win, frame: str, row: int, col: int,
                 color_pair: int, rows: int, cols: int):
    """Draw a multi-line sprite string at (row, col), clipping to screen."""
    for dy, line in enumerate(frame.split("\n")):
        r = row + dy
        c = col
        if r < 0 or r >= rows:
            continue
        start = 0
        if c < 0:
            start = -c
            c = 0
        visible = line[start:]
        if c >= cols or not visible:
            continue
        visible = visible[: cols - c]
        try:
            win.addstr(r, c, visible, color_pair)
        except curses.error:
            pass


# ---------------------------------------------------------------------------
# Entity
# ---------------------------------------------------------------------------

class Entity:
    def __init__(self, sprite_def: dict, x: float, y: int, color_pair: int):
        self.frames = sprite_def["frames"]
        self.speed = sprite_def["speed"]
        self.layer = sprite_def["layer"]
        self.color_pair = color_pair
        self.x = x        # float for sub-pixel movement
        self.y = y
        self._frame_idx = 0
        self._tick = 0

    @property
    def frame(self) -> str:
        return self.frames[self._frame_idx % len(self.frames)]

    def update(self):
        self.x += self.speed
        # Advance animation frame every 4 ticks (~0.4 s)
        self._tick += 1
        if self._tick >= 4:
            self._tick = 0
            self._frame_idx = (self._frame_idx + 1) % len(self.frames)

    def width(self) -> int:
        return _sprite_dims(self.frame)[0]

    def height(self) -> int:
        return _sprite_dims(self.frame)[1]

    def render(self, win, rows: int, cols: int):
        _draw_sprite(win, self.frame, self.y, int(self.x),
                     self.color_pair, rows, cols)

    def is_offscreen(self, cols: int) -> bool:
        w = self.width()
        if self.speed > 0 and self.x > cols:
            return True
        if self.speed < 0 and self.x + w < 0:
            return True
        return False


class StaticEntity(Entity):
    def update(self):
        pass

    def is_offscreen(self, cols: int) -> bool:
        return False


class CloudEntity(Entity):
    def __init__(self, sprite_def, x, y, color_pair, cols):
        super().__init__(sprite_def, x, y, color_pair)
        self._cols = cols

    def update(self):
        self.x += self.speed
        if self.x + self.width() < 0:
            self.x = float(self._cols)

    def is_offscreen(self, cols: int) -> bool:
        return False


class BirdEntity(Entity):
    """Bird flies across the sky, wraps around."""
    def __init__(self, sprite_def, x, y, color_pair, cols):
        super().__init__(sprite_def, x, y, color_pair)
        self._cols = cols

    def update(self):
        self.x += self.speed
        self._tick += 1
        if self._tick >= 6:
            self._tick = 0
            self._frame_idx = (self._frame_idx + 1) % len(self.frames)

    def is_offscreen(self, cols: int) -> bool:
        return self.x + self.width() < 0


# ---------------------------------------------------------------------------
# Animation Engine
# ---------------------------------------------------------------------------

class AnimationEngine:
    def __init__(self, stdscr):
        self.stdscr = stdscr
        self.color_pairs = {}
        self.entities: list[Entity] = []
        self.static_entities: list[Entity] = []
        self.next_spawn = time.time() + random.uniform(1.0, 3.0)
        self.next_bird = time.time() + random.uniform(5.0, 15.0)
        self._rows = 0
        self._cols = 0
        self._ground_row = 0

    # ------------------------------------------------------------------
    # Setup
    # ------------------------------------------------------------------

    def setup_colors(self):
        curses.start_color()
        curses.use_default_colors()
        pair_num = 1
        for key, (fg, bg) in COLOR_DEFS.items():
            curses.init_pair(pair_num, fg, bg)
            self.color_pairs[key] = curses.color_pair(pair_num)
            pair_num += 1

    def _color(self, key: str) -> int:
        return self.color_pairs.get(key, curses.A_NORMAL)

    def _setup_scene(self):
        """Rebuild all static/background entities for current terminal size."""
        self._rows, self._cols = self.stdscr.getmaxyx()
        ground_height = max(6, int(self._rows * GROUND_FRACTION))
        self._ground_row = self._rows - ground_height

        self.static_entities.clear()

        # Barn — anchored to right side, sitting on ground
        barn_frame = BARN["frames"][0]
        barn_lines = barn_frame.split("\n")
        barn_h = len(barn_lines)
        barn_w = max(len(l) for l in barn_lines)
        barn_x = max(0, self._cols - barn_w - 2)
        barn_y = self._ground_row - barn_h + 1
        self.static_entities.append(
            StaticEntity(BARN, barn_x, barn_y, self._color("BARN"))
        )

        # Trees — a couple scattered in the left half, behind animals
        tree_frame = TREE["frames"][0]
        tree_lines = tree_frame.split("\n")
        tree_h = len(tree_lines)
        tree_positions = [
            int(self._cols * 0.08),
            int(self._cols * 0.22),
        ]
        for tx in tree_positions:
            ty = self._ground_row - tree_h + 1
            self.static_entities.append(
                StaticEntity(TREE, tx, ty, self._color("TREE"))
            )

        # Hay bales — scattered along the ground
        bale_frame = HAY_BALE["frames"][0]
        bale_lines = bale_frame.split("\n")
        bale_h = len(bale_lines)
        bale_positions = [
            int(self._cols * 0.35),
            int(self._cols * 0.50),
        ]
        for bx in bale_positions:
            by = self._ground_row - bale_h + 1
            self.static_entities.append(
                StaticEntity(HAY_BALE, bx, by, self._color("HAY"))
            )

        # Clouds — three clouds at different heights, wrapping
        cloud_specs = [
            (CLOUD_1, random.randint(0, self._cols),     2),
            (CLOUD_2, random.randint(0, self._cols),     4),
            (CLOUD_3, random.randint(0, self._cols),     1),
        ]
        for cdef, cx, cy in cloud_specs:
            self.static_entities.append(
                CloudEntity(cdef, cx, cy, self._color("CLOUD"), self._cols)
            )

        # Remove any existing bird entities on resize
        self.entities = [e for e in self.entities
                         if not isinstance(e, BirdEntity)]

    # ------------------------------------------------------------------
    # Rendering
    # ------------------------------------------------------------------

    def _draw_sun(self):
        sun_x = max(0, self._cols - 10)
        sun_y = 1
        _draw_sprite(self.stdscr, SUN["frames"][0], sun_y, sun_x,
                     self._color("SUN"), self._rows, self._cols)

    def _draw_ground(self):
        cols = self._cols
        rows = self._rows
        fence_row = self._ground_row

        # Two-row fence: post tops then rail
        post_line = ("|   " * (cols // 4 + 1))[:cols]
        rail_line = ("=   " * (cols // 4 + 1))[:cols]
        try:
            self.stdscr.addstr(fence_row,     0, post_line, self._color("FENCE"))
            self.stdscr.addstr(fence_row + 1, 0, rail_line, self._color("FENCE"))
        except curses.error:
            pass

        # Grass strip below fence
        grass_row = fence_row + 2
        if grass_row < rows:
            try:
                self.stdscr.addstr(grass_row, 0, "~" * cols, self._color("GRASS"))
            except curses.error:
                pass

    def _draw_title(self):
        title = "~ asciifarm ~"
        x = max(0, (self._cols - len(title)) // 2)
        try:
            self.stdscr.addstr(0, x, title,
                               self._color("FARMER") | curses.A_BOLD)
        except curses.error:
            pass

    # ------------------------------------------------------------------
    # Spawning
    # ------------------------------------------------------------------

    def _too_crowded(self, speed: float, sprite_w: int) -> bool:
        """Return True if a same-direction entity is still near the spawn edge."""
        same_dir = [e for e in self.entities
                    if (e.speed > 0) == (speed > 0)
                    and not isinstance(e, BirdEntity)]
        min_gap = sprite_w + SAME_DIR_GAP
        for ent in same_dir:
            if speed > 0:
                # spawning from left; check nothing is still close to left edge
                if int(ent.x) < min_gap:
                    return True
            else:
                # spawning from right; check nothing is still close to right edge
                if int(ent.x) + ent.width() > self._cols - min_gap:
                    return True
        return False

    def _spawn_entity(self):
        sprite_def = _weighted_choice(SPAWN_POOL)
        speed = sprite_def["speed"]

        frame = sprite_def["frames"][0]
        lines = frame.split("\n")
        sprite_h = len(lines)
        sprite_w = max(len(l) for l in lines)

        if self._too_crowded(speed, sprite_w):
            return  # wait for gap to clear

        # Y: sprite sits on the fence line, randomised slightly in the ground band
        ground_band = self._rows - self._ground_row - 3
        y_jitter = random.randint(0, max(0, ground_band - sprite_h))
        y = self._ground_row - sprite_h + y_jitter

        x = float(-sprite_w - 2) if speed > 0 else float(self._cols + 2)

        color_pair = self._color(sprite_def["color_key"])
        self.entities.append(Entity(sprite_def, x, y, color_pair))

    def _spawn_bird(self):
        """Spawn a bird flying left across the sky."""
        bird_y = random.randint(1, max(2, self._ground_row - 6))
        bird_x = float(self._cols + 5)
        self.entities.append(
            BirdEntity(BIRD, bird_x, bird_y, self._color("BIRD"), self._cols)
        )

    # ------------------------------------------------------------------
    # Main loop
    # ------------------------------------------------------------------

    def run(self):
        self.setup_colors()
        curses.curs_set(0)
        self.stdscr.nodelay(True)
        self.stdscr.keypad(True)

        self._setup_scene()

        while True:
            frame_start = time.time()

            try:
                key = self.stdscr.getch()
            except curses.error:
                key = -1

            if key in (ord('q'), ord('Q'), 27):
                break

            # Handle resize
            rows, cols = self.stdscr.getmaxyx()
            if rows != self._rows or cols != self._cols:
                curses.resizeterm(rows, cols)
                self._setup_scene()

            if self._rows < MIN_ROWS or self._cols < MIN_COLS:
                self.stdscr.clear()
                msg = f"Terminal too small (min {MIN_COLS}x{MIN_ROWS})"
                try:
                    self.stdscr.addstr(0, 0, msg)
                except curses.error:
                    pass
                self.stdscr.refresh()
                time.sleep(FRAME_DELAY)
                continue

            # --- Render frame ---
            self.stdscr.erase()
            self._draw_sun()

            # Static + cloud entities (sorted by layer: clouds behind static)
            for se in sorted(self.static_entities, key=lambda e: e.layer):
                se.update()
                se.render(self.stdscr, self._rows, self._cols)

            self._draw_ground()
            self._draw_title()

            # Moving entities
            for ent in self.entities:
                ent.update()

            for ent in sorted(self.entities, key=lambda e: e.layer):
                ent.render(self.stdscr, self._rows, self._cols)

            # Prune offscreen
            self.entities = [e for e in self.entities
                             if not e.is_offscreen(self._cols)]

            now = time.time()

            # Spawn animal/vehicle
            if now >= self.next_spawn and len(self.entities) < MAX_ENTITIES:
                self._spawn_entity()
                self.next_spawn = now + random.uniform(MIN_SPAWN_INTERVAL,
                                                       MAX_SPAWN_INTERVAL)

            # Spawn bird
            if now >= self.next_bird:
                self._spawn_bird()
                self.next_bird = now + random.uniform(8.0, 20.0)

            self.stdscr.refresh()

            elapsed = time.time() - frame_start
            sleep_time = FRAME_DELAY - elapsed
            if sleep_time > 0:
                time.sleep(sleep_time)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main(stdscr):
    engine = AnimationEngine(stdscr)
    engine.run()


if __name__ == "__main__":
    try:
        curses.wrapper(main)
    except KeyboardInterrupt:
        pass
    sys.exit(0)
