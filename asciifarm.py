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
    SUN, CLOUD_1, CLOUD_2, BARN, HAY_BALE,
    SPAWN_POOL,
)

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

FPS = 10
FRAME_DELAY = 1.0 / FPS
MAX_ENTITIES = 10
MIN_SPAWN_INTERVAL = 2.0
MAX_SPAWN_INTERVAL = 6.0
GROUND_FRACTION = 0.20   # bottom 20% of screen is ground
MIN_COLS = 80
MIN_ROWS = 24

# Color key → (fg, bg) using curses color names
COLOR_DEFS = {
    "SKY":     (curses.COLOR_CYAN,    curses.COLOR_BLUE),
    "GROUND":  (curses.COLOR_GREEN,   curses.COLOR_GREEN),
    "DIRT":    (curses.COLOR_YELLOW,  curses.COLOR_BLACK),
    "SUN":     (curses.COLOR_YELLOW,  curses.COLOR_BLUE),
    "CLOUD":   (curses.COLOR_WHITE,   curses.COLOR_BLUE),
    "BARN":    (curses.COLOR_RED,     curses.COLOR_BLACK),
    "HAY":     (curses.COLOR_YELLOW,  curses.COLOR_BLACK),
    "ANIMAL":  (curses.COLOR_WHITE,   curses.COLOR_BLACK),
    "COW":     (curses.COLOR_WHITE,   curses.COLOR_BLACK),
    "HORSE":   (curses.COLOR_YELLOW,  curses.COLOR_BLACK),
    "DONKEY":  (curses.COLOR_WHITE,   curses.COLOR_BLACK),
    "SHEEP":   (curses.COLOR_WHITE,   curses.COLOR_BLACK),
    "DUCK":    (curses.COLOR_YELLOW,  curses.COLOR_BLACK),
    "CHICKEN": (curses.COLOR_WHITE,   curses.COLOR_BLACK),
    "TRACTOR": (curses.COLOR_YELLOW,  curses.COLOR_BLACK),
    "FARMER":  (curses.COLOR_CYAN,    curses.COLOR_BLACK),
    "FENCE":   (curses.COLOR_YELLOW,  curses.COLOR_BLACK),
    "GRASS":   (curses.COLOR_GREEN,   curses.COLOR_BLACK),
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


# ---------------------------------------------------------------------------
# Entity
# ---------------------------------------------------------------------------

class Entity:
    def __init__(self, sprite_def: dict, x: float, y: int, color_pair: int):
        self.frames = sprite_def["frames"]
        self.speed = sprite_def["speed"]
        self.layer = sprite_def["layer"]
        self.color_pair = color_pair
        self.x = x            # float for sub-pixel movement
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
        lines = self.frame.split("\n")
        for dy, line in enumerate(lines):
            row = self.y + dy
            col = int(self.x)
            if row < 0 or row >= rows:
                continue
            # Clip line to screen
            start = 0
            if col < 0:
                start = -col
                col = 0
            visible = line[start:]
            if col >= cols or not visible:
                continue
            visible = visible[: cols - col]
            try:
                win.addstr(row, col, visible, self.color_pair)
            except curses.error:
                pass  # ignore edge clipping errors

    def is_offscreen(self, cols: int) -> bool:
        w = self.width()
        if self.speed > 0 and self.x > cols:
            return True
        if self.speed < 0 and self.x + w < 0:
            return True
        return False


# ---------------------------------------------------------------------------
# Static entity (no movement)
# ---------------------------------------------------------------------------

class StaticEntity(Entity):
    def update(self):
        pass  # static elements don't move

    def is_offscreen(self, cols: int) -> bool:
        return False


# ---------------------------------------------------------------------------
# Scrolling cloud entity
# ---------------------------------------------------------------------------

class CloudEntity(Entity):
    def __init__(self, sprite_def, x, y, color_pair, cols):
        super().__init__(sprite_def, x, y, color_pair)
        self._cols = cols

    def update(self):
        self.x += self.speed
        # Wrap around when off left edge
        if self.x + self.width() < 0:
            self.x = float(self._cols)

    def is_offscreen(self, cols: int) -> bool:
        return False  # clouds wrap, never despawn


# ---------------------------------------------------------------------------
# Animation Engine
# ---------------------------------------------------------------------------

class AnimationEngine:
    def __init__(self, stdscr):
        self.stdscr = stdscr
        self.color_pairs = {}
        self.entities: list[Entity] = []
        self.static_entities: list[StaticEntity] = []
        self.next_spawn = time.time() + random.uniform(MIN_SPAWN_INTERVAL, MAX_SPAWN_INTERVAL)
        self._rows = 0
        self._cols = 0
        self._ground_row = 0
        self._fence_row = 0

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
        """Build static entities for the current terminal size."""
        self._rows, self._cols = self.stdscr.getmaxyx()
        ground_height = max(4, int(self._rows * GROUND_FRACTION))
        self._ground_row = self._rows - ground_height
        self._fence_row = self._ground_row

        self.static_entities.clear()

        # Barn — right third of screen, sitting on ground
        barn_lines = BARN["frames"][0].split("\n")
        barn_h = len(barn_lines)
        barn_w = max(len(l) for l in barn_lines)
        barn_x = max(0, self._cols - barn_w - 4)
        barn_y = self._ground_row - barn_h
        self.static_entities.append(
            StaticEntity(BARN, barn_x, barn_y, self._color("BARN"))
        )

        # Hay bales — scattered along ground
        bale_frames = HAY_BALE["frames"]
        bale_lines = bale_frames[0].split("\n")
        bale_h = len(bale_lines)
        bale_positions = [
            int(self._cols * 0.15),
            int(self._cols * 0.38),
            int(self._cols * 0.55),
        ]
        for bx in bale_positions:
            by = self._ground_row - bale_h
            self.static_entities.append(
                StaticEntity(HAY_BALE, bx, by, self._color("HAY"))
            )

        # Clouds — wrap-around, start at random x positions
        c1 = CloudEntity(CLOUD_1, random.randint(0, self._cols), 1,
                         self._color("CLOUD"), self._cols)
        c2 = CloudEntity(CLOUD_2, random.randint(0, self._cols), 2,
                         self._color("CLOUD"), self._cols)
        self.static_entities.extend([c1, c2])

    # ------------------------------------------------------------------
    # Rendering
    # ------------------------------------------------------------------

    def _draw_sky(self):
        """Fill sky rows with sky color."""
        sky_attr = self._color("SKY")
        for row in range(self._ground_row):
            try:
                self.stdscr.addstr(row, 0, " " * self._cols, sky_attr)
            except curses.error:
                pass

    def _draw_sun(self):
        """Draw the sun in the top-right area."""
        sun_text = SUN["frames"][0]
        lines = sun_text.split("\n")
        sun_x = max(0, self._cols - 12)
        sun_y = 1
        for dy, line in enumerate(lines):
            row = sun_y + dy
            col = sun_x
            if row >= self._ground_row:
                break
            try:
                self.stdscr.addstr(row, col, line, self._color("SUN"))
            except curses.error:
                pass

    def _draw_ground(self):
        """Draw the ground strip with grass and fence."""
        rows, cols = self._rows, self._cols

        # Fence line
        fence_segment = "|   "
        fence_line = (fence_segment * (cols // len(fence_segment) + 1))[:cols]
        try:
            self.stdscr.addstr(self._fence_row, 0, fence_line, self._color("FENCE"))
        except curses.error:
            pass

        # Grass row just below fence
        grass_row = self._fence_row + 1
        if grass_row < rows:
            try:
                self.stdscr.addstr(grass_row, 0, "~" * cols, self._color("GRASS"))
            except curses.error:
                pass

        # Dirt fill for remaining ground rows
        for row in range(grass_row + 1, rows):
            try:
                self.stdscr.addstr(row, 0, " " * cols, self._color("DIRT"))
            except curses.error:
                pass

    def _draw_title(self):
        """Draw a small title banner."""
        title = " asciifarm "
        x = max(0, (self._cols - len(title)) // 2)
        try:
            self.stdscr.addstr(0, x, title,
                               self._color("FARMER") | curses.A_BOLD)
        except curses.error:
            pass

    # ------------------------------------------------------------------
    # Spawning
    # ------------------------------------------------------------------

    def _spawn_entity(self):
        sprite_def = _weighted_choice(SPAWN_POOL)
        speed = sprite_def["speed"]

        frame = sprite_def["frames"][0]
        lines = frame.split("\n")
        sprite_h = len(lines)
        sprite_w = max(len(l) for l in lines)

        # Place y so sprite sits on the fence/ground line
        # Randomise slightly within the ground band
        ground_band = self._rows - self._ground_row - 1
        y_offset = random.randint(0, max(0, ground_band - sprite_h))
        y = self._ground_row - sprite_h + y_offset

        if speed > 0:
            # moves right → start off left edge
            x = float(-sprite_w - 2)
        else:
            # moves left → start off right edge
            x = float(self._cols + 2)

        color_pair = self._color(sprite_def["color_key"])
        entity = Entity(sprite_def, x, y, color_pair)
        self.entities.append(entity)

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

            # Handle input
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

            # --- Draw background ---
            self.stdscr.erase()
            self._draw_sky()
            self._draw_sun()

            # Update & draw clouds / static elements
            for se in self.static_entities:
                se.update()
                se.render(self.stdscr, self._rows, self._cols)

            self._draw_ground()
            self._draw_title()

            # --- Update & draw moving entities ---
            for ent in self.entities:
                ent.update()

            # Sort by layer then render
            for ent in sorted(self.entities, key=lambda e: e.layer):
                ent.render(self.stdscr, self._rows, self._cols)

            # Remove offscreen entities
            self.entities = [e for e in self.entities
                             if not e.is_offscreen(self._cols)]

            # Spawn new entity?
            now = time.time()
            if now >= self.next_spawn and len(self.entities) < MAX_ENTITIES:
                self._spawn_entity()
                self.next_spawn = now + random.uniform(MIN_SPAWN_INTERVAL,
                                                       MAX_SPAWN_INTERVAL)

            self.stdscr.refresh()

            # Frame rate cap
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
