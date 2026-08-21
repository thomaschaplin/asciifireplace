# asciifarm

Enjoy the farm animals from the safety of your own terminal!

`asciifarm` is a farmyard animation in ASCII art — a down-on-the-farm
tribute to the wonderful [asciiquarium](https://github.com/cmatsuoka/asciiquarium),
built with the same technology (Perl, `Term::Animation` and `Curses`)
and the same basic logic.

```
              .--.                                        \  |  /
           .-(    ).           /..\                        .--.
          (___.__)__)                     /..\         --  |  |  --
                                                           `--'
                                                          /  |  \
----+---------+---------+---------+---------+---------+---------+----
    |         |         |         |         |         |         |
----+---------+---------+---------+---------+---------+---------+----
,.;'"`,~,.'";.`,',;"~',.`,;'",.;'"`,~,.'";.`,',;"~',.`,;'",.;'"`,~,.'
                                                    ___________
   ^__^                 \|/                       _/___________\_
   (oo)\_______         <o)                      / _____________ \
   (__)\       )\/\    (\_\)     ^..^     /     / /|     _     |\ \
       ||----w |        (_/    /_/\_____/      /_/ |    (o)    | \_\
       ||     ||         ||       /\   /\     /____|___________|____\
        \|                                    |      _________      |
         |/       ,%%,                        |     |\       /|     |
        \|        %(  )__,                    |     | \     / |     |
         |/       %(,,)   \______________     |     |  \   /  |     |
                    \\                   )~~, |     |  /   \  |     |
                     \|---------------|( \ \  |     | /     \ |     |
                      ||              ||      |_____|/_______\|_____|
```

The pasture is home to cows, horses, pigs, sheep, goats, cats,
chickens, roosters, hens trailing their chicks, and ducks — all
strolling, trotting and galloping (with animated legs to match)
beneath a fence line, a sunny sky, drifting clouds and passing birds.
Corn sways in the breeze between the scarecrow and the big red barn,
butterflies flutter up from startled animals, and every so often
something bigger rolls through: a tractor (sometimes towing a hay
wagon), the farmer with his pitchfork, the farm dog at full tilt — or
a fox, and you'd better hope the chickens are quick. All in glorious
color.

## Requirements

asciifarm requires two Perl modules, both available from
[CPAN](https://metacpan.org):

* [Term::Animation](https://metacpan.org/pod/Term::Animation)
* [Curses](https://metacpan.org/pod/Curses)

Like asciiquarium, it only runs on platforms with a curses library, so
Windows is not supported (though it may work under Cygwin or WSL).

### Debian / Ubuntu

```sh
sudo apt install libcurses-perl
sudo cpan Term::Animation
```

(Debian also packages Term::Animation as `libterm-animation-perl`.)

### Anywhere else

```sh
cpan Curses Term::Animation
```

## Running it

```sh
./asciifarm
```

Or copy it somewhere on your `PATH`:

```sh
install -m 755 asciifarm /usr/local/bin/asciifarm
```

### Keys

| Key | Action                        |
|-----|-------------------------------|
| `q` | quit                          |
| `r` | redraw (rebuilds the scene)   |
| `p` | pause / unpause               |

Resized your terminal? Press `r` to rebuild the farm to fit.

## Tests

The artwork and helpers are validated headlessly (no terminal needed):

```sh
prove t/
```

## Credits

* [asciiquarium](https://github.com/cmatsuoka/asciiquarium) by Kirk
  Baucom, which this program is lovingly modeled on — the animation
  engine usage, scene structure and program logic follow it closely.
* [Term::Animation](https://metacpan.org/pod/Term::Animation), also by
  Kirk Baucom, which does all the heavy lifting.
* Some critters are adapted from traditional ASCII art — the cow will
  be familiar to any `cowsay` user.

## License

GPL v2, the same license as asciiquarium — see [COPYING](COPYING).
