#!/usr/bin/env python3
"""Record docs/assets/demo.gif: the real asciifireplace in a real terminal.

    pip install pyte pillow     # plus ffmpeg and the JetBrains Mono font
    python3 scripts/demo/record.py docs/assets/demo.gif

asciifireplace runs in a pseudo-terminal, its output is fed through a
terminal emulator (pyte), and the screen is drawn as a frame at a steady
rate. Partway through, `l` is pressed to put another log on.
"""

import os
import pty
import select
import subprocess
import sys
import tempfile
import time

import pyte
from PIL import Image, ImageDraw, ImageFont

COLS, ROWS = 84, 28
FONT_SIZE = 15
PAD = 18
TITLE_H = 34
FPS = 12
FONT_DIR = os.environ.get("FONT_DIR", "/usr/share/fonts/truetype/jetbrains-mono")
HERE = os.path.dirname(os.path.abspath(__file__))
PROGRAM = os.path.join(HERE, "..", "..", "asciifireplace")

# (seconds to record, keys to press afterwards)
SCRIPT = [(3.0, ""), (4.5, "l"), (4.5, "")]

THEME = {  # pyte colour name -> RGB, normal and bold (bright)
    "default": ((220, 223, 228), (255, 255, 255)),
    "black": ((70, 74, 82), (120, 124, 132)),
    "red": ((178, 52, 44), (255, 92, 60)),
    "green": ((110, 170, 90), (150, 220, 120)),
    "brown": ((160, 110, 50), (255, 205, 70)),
    "yellow": ((160, 110, 50), (255, 205, 70)),
    "blue": ((97, 175, 239), (140, 200, 255)),
    "magenta": ((198, 120, 221), (230, 160, 245)),
    "cyan": ((86, 182, 194), (130, 220, 230)),
    "white": ((160, 163, 168), (245, 245, 245)),
}
BG = (24, 22, 21)
WINDOW_BG = (16, 15, 14)

_fonts = {}


def font(bold):
    if bold not in _fonts:
        name = "JetBrainsMono-Bold.ttf" if bold else "JetBrainsMono-Regular.ttf"
        _fonts[bold] = ImageFont.truetype(os.path.join(FONT_DIR, name), FONT_SIZE)
    return _fonts[bold]


CELL_H = int(FONT_SIZE * 1.3)


def render(screen):
    cell_w = font(False).getlength("M")
    w = int(PAD * 2 + cell_w * COLS)
    h = int(TITLE_H + PAD * 2 + CELL_H * ROWS)
    img = Image.new("RGB", (w, h), WINDOW_BG)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=10, fill=BG)
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        cx, cy = PAD + 6 + i * 20, TITLE_H // 2 + 2
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=c)
    title = "asciifireplace"
    tf = font(False)
    d.text(((w - tf.getlength(title)) / 2, 9), title, font=tf, fill=(130, 125, 120))
    top = TITLE_H + PAD - 6
    for y in range(ROWS):
        line = screen.buffer[y]
        for x in range(COLS):
            ch = line[x]
            if not ch.data.strip():
                continue
            normal, bright = THEME.get(ch.fg, THEME["default"])
            d.text((PAD + x * cell_w, top + y * CELL_H + 1), ch.data,
                   font=font(ch.bold), fill=bright if ch.bold else normal)
    return img


def record():
    screen = pyte.Screen(COLS, ROWS)
    stream = pyte.ByteStream(screen)
    pid, fd = pty.fork()
    if pid == 0:
        import fcntl, struct, termios
        fcntl.ioctl(0, termios.TIOCSWINSZ, struct.pack("HHHH", ROWS, COLS, 0, 0))
        os.environ["TERM"] = "xterm-256color"
        os.execv(sys.executable, [sys.executable, PROGRAM])

    def pump(seconds):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            r, _, _ = select.select([fd], [], [], 0.005)
            if r:
                try:
                    stream.feed(os.read(fd, 65536))
                except OSError:
                    return

    pump(2.0)  # let it start up and settle
    frames = []
    for seconds, keys in SCRIPT:
        for _ in range(int(seconds * FPS)):
            pump(1.0 / FPS)
            frames.append(render(screen))
        if keys:
            os.write(fd, keys.encode())
    os.write(fd, b"q")
    pump(0.5)
    os.waitpid(pid, 0)
    return frames


def write_gif(frames, out):
    with tempfile.TemporaryDirectory() as tmp:
        for i, img in enumerate(frames):
            img.save(os.path.join(tmp, f"{i:05d}.png"))
        subprocess.run([
            "ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS),
            "-i", os.path.join(tmp, "%05d.png"),
            "-vf", "split[a][b];[a]palettegen=max_colors=64:stats_mode=full[p];"
                   "[b][p]paletteuse=dither=none:diff_mode=rectangle",
            "-loop", "0", out,
        ], check=True)


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: record.py <out.gif>")
    frames = record()
    write_gif(frames, sys.argv[1])
    print(f"wrote {sys.argv[1]} ({len(frames)} frames)")


if __name__ == "__main__":
    main()
