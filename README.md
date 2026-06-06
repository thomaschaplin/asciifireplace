# asciifarm

Enjoy the farm animals from the safety of your own terminal!

A terminal farm animation inspired by [asciiquarium](https://github.com/cmatsuoka/asciiquarium).

## Features

- Cows, chickens, pigs, sheep, and ducks walking across the screen
- Birds and butterflies in the sky
- Occasional tractor, horse, or farmer passing through
- Scrolling clouds and a static sun
- Barn and fence
- Color support (requires a color-capable terminal)

## Requirements

```
Perl 5.10+
Term::Animation 2.0+   (CPAN)
Curses                 (system package)
```

## Installation

```bash
# Debian / Ubuntu
sudo apt-get install libcurses-perl
sudo cpanm Term::Animation

# Fedora / RHEL
sudo dnf install perl-Curses
sudo cpanm Term::Animation

# macOS (Homebrew)
brew install perl
cpanm Curses Term::Animation
```

## Running

```bash
chmod +x asciifarm
./asciifarm
```

## Options

```
-c   Classic mode (no color)
-h   Help
```

## Keys

```
q   Quit
p   Pause / resume
r   Redraw (also handles terminal resize)
```
