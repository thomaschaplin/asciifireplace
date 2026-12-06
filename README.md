<h1 align="center">🔥 asciifireplace</h1>

<p align="center"><strong>Pull up a chair. There's a fire going in your terminal.</strong></p>

<p align="center">
  <a href="https://github.com/thomaschaplin/asciifireplace/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/thomaschaplin/asciifireplace/actions/workflows/ci.yml/badge.svg"></a>
  <a href="https://github.com/thomaschaplin/asciifireplace/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/thomaschaplin/asciifireplace"></a>
  <img alt="Python 3.8+" src="https://img.shields.io/badge/python-3.8%2B-blue">
  <img alt="No dependencies" src="https://img.shields.io/badge/dependencies-none-brightgreen">
  <a href="COPYING"><img alt="License: GPL v2+" src="https://img.shields.io/badge/license-GPL%20v2%2B-orange"></a>
</p>

<p align="center">
  <img alt="A brick fireplace in a terminal: flames flicker and sway over two logs, then a third log drops in and the fire leaps up" src="docs/assets/demo.gif" width="760">
</p>

A crackling fire for your terminal, in the spirit of
[asciiquarium](https://github.com/cmatsuoka/asciiquarium). Leave it
running on a spare screen, in a tmux pane, or on the office TV in
December.

```bash
brew install thomaschaplin/tap/asciifireplace
asciifireplace
```

## What's burning

- **Real flames, not a loop.** The fire is simulated as it runs, so it
  never repeats. Flames flicker, lean in the draught, and fall back.
- **Logs that burn down.** They settle into the grate, catch, glow,
  char and crumble away. A log resting on top drops into the gap below.
- **More wood, bigger fire.** One log gives a modest glow and three give
  a roaring blaze. When it gets low, someone puts another log on, so the
  fire never goes out.
- **Sparks and embers.** Sparks drift up the chimney, with a burst when a
  log lands, and the bed of the fire glows underneath.
- **Your turn.** Press `l` to throw on a log and watch it catch. If the
  grate is full, `l` gives the fire a poke instead.
- **Fits any terminal.** It redraws itself when you resize the window.
  On a tiny terminal you get just the fire.
- **Featherweight.** One Python file, no dependencies, and about 2% of
  one CPU core on an 80×24 terminal.

## Install

**Homebrew** (macOS and Linux):

```bash
brew install thomaschaplin/tap/asciifireplace
```

**Anywhere with Python 3.8 or newer.** It's a single file, so you can
just download it:

```bash
curl -fsSLo asciifireplace https://raw.githubusercontent.com/thomaschaplin/asciifireplace/main/asciifireplace
chmod +x asciifireplace
./asciifireplace
```

It draws with Python's built-in `curses` module, which comes with Python
on macOS, Linux and WSL. On native Windows, run
`pip install windows-curses` first.

## Keys

| Key           | What it does                              |
|---------------|-------------------------------------------|
| `l` / `Enter` | throw another log on, or poke the fire    |
| `p` / `space` | pause and unpause                         |
| `r`           | redraw                                    |
| `q` / `Esc`   | put the fire out (quit)                   |

```text
usage: asciifireplace [-h] [-v] [--snapshot]

  -h, --help     show help and exit
  -v, --version  show the version and exit
  --snapshot     print one frame as plain text and exit
```

## How the fire works

The flames aren't drawn: they're a little heat simulation. The firebox
is a grid of heat values, and every frame:

1. **The fire bed heats up** under each burning log. Each spot flares at
   random, and some patches burn hotter than others for a while. That's
   what makes tongues of flame start and stop.
2. **Heat rises.** Each cell becomes the average of the cells below it,
   minus a little cooling. Heat spreads and fades as it climbs, so flames
   come out as smooth shapes rather than noise. A wandering draught nudges
   rows sideways, which makes the fire lean and sway.
3. **Heat becomes characters.** Each cell's heat picks a character and a
   colour:

   ```text
   cool  .  :  ^  *  (  %  #  @  hot
         dim red → red → yellow → white
   ```

How much wood is burning sets how far the heat climbs. A fresh log
catches over a few seconds, burns steadily, then dies down, so the fire
swells and settles on its own.

The brickwork, mantel and hearth are drawn once. Each frame starts from
that picture, with the fire, logs and sparks painted on top. It's copied
to the terminal in runs of the same colour, and curses only sends the
cells that changed.

## Development

```bash
python3 -m unittest discover tests        # headless; no terminal needed
./asciifireplace --snapshot               # one frame as plain text
python3 scripts/demo/record.py docs/assets/demo.gif   # re-record the GIF
```

The tests check that the fire burns and never goes out, that logs drop
in, catch, burn down and get replaced, that more logs make a bigger fire,
that `l` always does something, and that nothing escapes the firebox.
They run at terminal sizes from 1×1 up to 220×60. CI runs them on Linux
and macOS with Python 3.8 and 3.15.

Recording the GIF needs `pip install pyte pillow`, plus ffmpeg and the
JetBrains Mono font.

### Releasing

1. Set `VERSION` in `asciifireplace`, then commit.
2. Tag the commit and push the tag: `git tag v1.2.3 && git push origin v1.2.3`.

The [release workflow](.github/workflows/release.yml) runs the tests,
checks the version matches the tag, and publishes the GitHub release. It
then updates the formula in
[thomaschaplin/homebrew-tap](https://github.com/thomaschaplin/homebrew-tap),
if the repository has a `HOMEBREW_TAP_GITHUB_TOKEN` secret (a token that
can push to the tap). Afterwards, the
[homebrew workflow](.github/workflows/homebrew.yml) installs it from the
tap on macOS and Linux and runs `brew test`.

## Credits

Inspired by [asciiquarium](https://github.com/cmatsuoka/asciiquarium) by
Kirk Baucom. No code is shared with it.

## License

GPL v2 or later. See [COPYING](COPYING).
