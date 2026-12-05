# asciifarm

Enjoy the farm animals from the safety of your own terminal!

`asciifarm` is a farmyard in ASCII art, in the spirit of the wonderful
[asciiquarium](https://github.com/cmatsuoka/asciiquarium). It's a single
Python file with **no dependencies**: if you have Python 3, you can run it.

```
                                                                                   ____\  |  /
                                                                                 /\ || /\---. .'
                                                   .--.                         |  |  |  |   ) --
                                                .-(    ).                        \ |  | /---' '.
              .--.                             (___.__)__)                        \ \/ /  |  \
           .-(    ).                                                               \__/
     \/   (__.-~~~-.)                                                               ||
._.-~'^'~-..'  ~ ~  '.-~'^~-._._.-~'^'~-._.-~^~-.__.-~'^~-._._.-~'^'~-._.-~^~-.__.-~'^~-._._.-~'^'~-
--+-------(  ~    ~   )---+-------+-------+-------+-------+-------+-------+-------+-------+-------+-
--+-------+'.  ~   ~.'----+-------+-------+-------+-------+-------+-------+-------+-------+-------+-
  |       |  '-.__.-'     |       |       |       |       |       |       |       |       |       |
               | |
               | |

                                                              .-,
                                                              _\ \
                                             moo          ___/  o \
            .------------------------.                    \_____   \____________,/
|          /   @@@@       @@@         \                }{    |/ \               |
|         /(  @@@@@@     @@@@@         \                     '   \ ____.-'''''-._
          | \  @@@@       @@            \  /\ }{              | | _.-' __________'-._      .--.
          |  \___________________/\      \/  \_               ".-'    |\        /|   '-.  /    \
          *    || ||  w     || ||  \      o  _)               /_______| \  ..  / |______\|------|
               || ||        || ||   \______(_)                 |      |  \    /  |      ||      |
               "" ""        "" ""      ,\|/,                   | [==] |   \  /   | [==] ||      |
                                                               |      |   /  \   |      ||------|
                                                               |      |  /    \  |      ||      |
                                                               |      | /      \ |      ||      |
                                                               |______|/________\|______||______|
\\|       %     * |//\|/|//\\|   \|/ o \|/      \|/|//         \|/    o \\| @  %  @       \|/\\|\|/
```

Cows, sheep, pigs, horses, goats, ducks, cats and chickens (some with a
line of chicks in tow) wander the pasture at their own pace. They stop to
graze or peck, and now and then they say something. Overhead, clouds drift
past the sun, birds flit by and butterflies wander the field.

Every so often something bigger turns up:

* on the ground: a tractor, the farmer with a pitchfork, a dog chasing
  the cat, a fox chasing a chicken, or a stampede
* in the sky: a hot air balloon, a flock of geese, a plane towing a
  banner, or a UFO

It's all in colour, and it scales to whatever size your terminal is.

## Running it

```sh
./asciifarm
```

Or put it somewhere on your `PATH`:

```sh
install -m 755 asciifarm /usr/local/bin/asciifarm
```

It needs Python 3.6 or newer, which comes with the `curses` module it
draws with on Linux, macOS and WSL. On native Windows, `pip install
windows-curses` first.

### Keys

| Key           | Action                       |
|---------------|------------------------------|
| `q` / `Esc`   | quit                         |
| `p` / `space` | pause / unpause              |
| `r`           | redraw (builds a new farm)   |

The farm rebuilds itself to fit when you resize the terminal.

## How it works

Everything is a sprite: a list of frames, a position, a velocity and a
depth. Each tick the sprites move, then they're painted back to front
onto a plain character grid, and that grid is copied to the terminal in
runs of the same colour. Curses only sends the cells that changed, so
the program uses very little CPU (about 1–2% on an 80×24 terminal).

Art is drawn facing right and mirrored automatically for the trip left.
An optional mask with the same shape as the art sets the colour of each
character. Depth follows the field: animals further up the pasture walk
behind the barn, and animals nearer the bottom walk in front of it.

Adding an animal means drawing it once, plus a second set of legs for
the walking stride, and adding one line to `build_species()`. Colours
can be given per character (`{"@": "K"}` for a cow's patches) or by
position, and are flipped along with the art.

## Tests

The tests run headless, without a terminal. They check that the art and
masks line up, run the farm at sizes from 1×1 up to 220×60, and send
every event across the screen:

```sh
python3 -m unittest discover tests
```

`./asciifarm --snapshot` prints a single frame as plain text, which is
handy for checking art.

## Credits

Inspired by [asciiquarium](https://github.com/cmatsuoka/asciiquarium)
by Kirk Baucom. No code is shared with it.

## License

GPL v2 or later. See [COPYING](COPYING).
