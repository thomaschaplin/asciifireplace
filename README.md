# asciifireplace

Sit by the fire, from the comfort of your own terminal.

`asciifireplace` is a crackling fire in ASCII art, in the spirit of the
wonderful [asciiquarium](https://github.com/cmatsuoka/asciiquarium).
It's a single Python file with **no dependencies**: if you have Python 3,
you can run it.

```
___|_____|_____|_____|_____|_____|_____|_____|_____|_____|_____|_____|_____|____
|_____|_____|_____|_____|_____|_____|_____|_____|_____|_____|_____|_____|_____|_
___|_____|_____|_____|_____|_____|_____|_____|_____|_____|_____|_____|_____|____
|_____|_____|_____|_____|_____|_____|_____|_____|_____|_____|_____|_____|_____|_
___|_____|__ _____________________________________________________ __|_____|____
|_____|_____[_____________________________________________________]_____|_____|_
___|_____|_____\____/  |       |       |       |       |  \____/_____|_____|____
|_____|_____|__|____ _____________________________________ ____|__|_____|_____|_
___|_____|_____|   ||                                     ||   |_____|_____|____
|_____|_____|__|___||         .. .                        ||___|__|_____|_____|_
___|_____|_____|    |       ....:..          .            |    |_____|_____|____
|_____|_____|__|____|      ::::^:^..                      |____|__|_____|_____|_
___|_____|_____|   ||    :^^***(***:        .             ||   |_____|_____|____
|_____|_____|__|___||     :^.*(((((^:             ..      ||___|__|_____|_____|_
___|_____|_____|    |    ..^^*((%((*^    .:..   ..... .   |    |_____|_____|____
|_____|_____|__|____|   :**(*((.((*:  .:*^:: ..::^:.      |____|__|_____|_____|_
___|_____|_____|   ||    ^*(*(*((((^:   ^*(*^^^*^^.^:.    ||   |_____|_____|____
|_____|_____|__|___||    :*(((((*_.*____:_____(%****^^.   ||___|__|_____|_____|_
___|_____|_____|    |  :^***(%#(______________)%%(%(***.  |    |_____|_____|____
|_____|_____|__|____|.(_.__________*_^:((______________   |____|__|_____|_____|_
___|_____|_____|   || (______________)*((______________)  ||   |_____|_____|____
|_____|_____|__|___||..*oo::.**.o.@*o**.o:o*.::.:.*@@.:.,,||___|__|_____|_____|_
___________ ________|_____________________________________|________ ____________
           [_______________________________________________________]
```

The fire burns in a brick fireplace under a wooden mantel. The flames
flicker, sway in the draught and leap up when a new log goes on. Logs
settle into the grate, glow as they burn, char and crumble away. When the
fire gets low, someone puts another log on, so it never goes out.
Or press `l` to put one on yourself: it drops into the grate and the
fire leaps up. If the grate is full, `l` gives the fire a poke instead. Sparks
drift up the chimney, and embers glow in the bed of the fire.

It's all in colour, and it fits whatever size your terminal is.

## Running it

```sh
./asciifireplace
```

Or put it somewhere on your `PATH`:

```sh
install -m 755 asciifireplace /usr/local/bin/asciifireplace
```

It needs Python 3.6 or newer, which comes with the `curses` module it
draws with on Linux, macOS and WSL. On native Windows, `pip install
windows-curses` first.

### Keys

| Key           | Action                                  |
|---------------|-----------------------------------------|
| `l` / `Enter` | put another log on, or poke the fire    |
| `p` / `space` | pause / unpause                         |
| `r`           | redraw                                  |
| `q` / `Esc`   | quit                                    |

The fireplace rebuilds itself to fit when you resize the terminal.

## How it works

The flames aren't drawn: they're simulated. The firebox is a grid of
heat values. Each frame, the bed of the fire is heated under the logs,
sparking at random, and every cell above takes the average of the cells
below it, a little cooler. Heat rises, spreads and fades, so flames come
out as smooth tongues that start, stop and lean with a wandering
draught. Each cell's heat picks its character and colour, from a dim red
`.` at the tips to a white-hot `@` at the base.

The brick wall, stone surround, mantel and hearth are drawn once. Each
frame starts from that picture, and the fire, logs and sparks are
painted on top. The result is copied to the terminal in runs of the same
colour, and curses only sends the cells that changed. That's about 2% CPU
on an 80x24 terminal.

## Tests

The tests run headless, without a terminal. They check that the fire
burns and never goes out, that logs drop in, catch, burn down and are
replaced, that the grate holds no more than three logs, and that nothing
escapes the firebox, at sizes from 1x1 up to 220x60:

```sh
python3 -m unittest discover tests
```

`./asciifireplace --snapshot` prints a single frame as plain text.

## Credits

Inspired by [asciiquarium](https://github.com/cmatsuoka/asciiquarium)
by Kirk Baucom. No code is shared with it.

## License

GPL v2 or later. See [COPYING](COPYING).
