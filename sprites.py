# sprites.py — ASCII art sprite definitions for asciifarm

# Each sprite definition:
# {
#   "frames": [str, ...],    multi-line ASCII string per animation frame
#   "color_key": str,        key into COLOR_KEYS in asciifarm.py
#   "speed": float,          cols/tick, negative = moves left
#   "layer": int,            z-order (higher = drawn on top)
# }

# ---------------------------------------------------------------------------
# Background / static elements
# ---------------------------------------------------------------------------

SUN = {
    "frames": [
        "  \\|/ \n"
        " --O--\n"
        "  /|\\ ",
    ],
    "color_key": "SUN",
    "speed": 0,
    "layer": 0,
}

CLOUD_1 = {
    "frames": [
        "  .---.  \n"
        " (       )\n"
        "  `-----' ",
    ],
    "color_key": "CLOUD",
    "speed": -0.3,
    "layer": 0,
}

CLOUD_2 = {
    "frames": [
        "   .-----.   \n"
        "  (         )\n"
        "   `---------'",
    ],
    "color_key": "CLOUD",
    "speed": -0.2,
    "layer": 0,
}

BARN = {
    "frames": [
        "      /\\\n"
        "     /  \\\n"
        "    / /\\ \\\n"
        "   /______\\\n"
        "  || |  | ||\n"
        "  || |[]| ||\n"
        "  ||_|__|_||\n"
        "  |_________|",
    ],
    "color_key": "BARN",
    "speed": 0,
    "layer": 1,
}

HAY_BALE = {
    "frames": [
        " .------.\n"
        " |{####}|\n"
        " `------'",
    ],
    "color_key": "HAY",
    "speed": 0,
    "layer": 1,
}

# ---------------------------------------------------------------------------
# Animals — right-facing
# ---------------------------------------------------------------------------

PIG = {
    "frames": [
        # frame 1
        "   ,---.  \n"
        "  ( oo  )~\n"
        "  (  =  ) \n"
        "   `---'  \n"
        "   /|  |/ ",
        # frame 2
        "   ,---.  \n"
        "  ( oo  )~\n"
        "  (  =  ) \n"
        "   `---'  \n"
        "  _/    \\_ ",
    ],
    "color_key": "PIG",
    "speed": 0.4,
    "layer": 3,
}

DUCK = {
    "frames": [
        # frame 1
        "    __  \n"
        "  _(oo)>\n"
        " (______)",
        # frame 2
        "    __  \n"
        "  _(oo)>\n"
        " (___())",
    ],
    "color_key": "DUCK",
    "speed": 0.5,
    "layer": 3,
}

COW = {
    "frames": [
        # frame 1
        "   /\\ /\\   \n"
        "  ( oo  )  \n"
        "  |  == |--oo\n"
        "  | /\\  |  \n"
        "  /    \\   ",
        # frame 2
        "   /\\ /\\   \n"
        "  ( oo  )  \n"
        "  |  == |--oo\n"
        "  |/    |  \n"
        "  |    /   ",
    ],
    "color_key": "COW",
    "speed": 0.3,
    "layer": 3,
}

HORSE = {
    "frames": [
        # frame 1
        "   ,###,   \n"
        "  ( o  )-->|\n"
        "  /------\\ \n"
        "  /|    |\\ ",
        # frame 2
        "   ,###,   \n"
        "  ( o  )-->|\n"
        "  /------\\ \n"
        "  |\\    /| ",
    ],
    "color_key": "HORSE",
    "speed": 0.7,
    "layer": 3,
}

DONKEY = {
    "frames": [
        # frame 1
        "  /||\\ \n"
        " ( uu )-->\n"
        " /------\\ \n"
        " /|    |\\ ",
        # frame 2
        "  /||\\ \n"
        " ( uu )-->\n"
        " /------\\ \n"
        " |\\    /| ",
    ],
    "color_key": "DONKEY",
    "speed": 0.35,
    "layer": 3,
}

CHICKEN = {
    "frames": [
        # frame 1
        "  ,v,  \n"
        " (o )>-\\\n"
        "  ) (  \n"
        " (___)  ",
        # frame 2
        "  ,v,  \n"
        " (o )>-/\n"
        "  ) (  \n"
        " (___)  ",
    ],
    "color_key": "CHICKEN",
    "speed": 0.6,
    "layer": 3,
}

GOAT = {
    "frames": [
        # frame 1
        "  Y   Y  \n"
        " ( o o )>\n"
        " ( ~~~ ) \n"
        "  /|  |\\ ",
        # frame 2
        "  Y   Y  \n"
        " ( o o )>\n"
        " ( ~~~ ) \n"
        "  _|  |_ ",
    ],
    "color_key": "GOAT",
    "speed": 0.45,
    "layer": 3,
}

RABBIT = {
    "frames": [
        # frame 1
        " /\\ /\\ \n"
        "(  . . )>\n"
        " ( --- ) \n"
        "  /|  |/ ",
        # frame 2
        " /\\ /\\ \n"
        "(  . . )>\n"
        " ( --- ) \n"
        " _/    \\_ ",
    ],
    "color_key": "RABBIT",
    "speed": 0.8,
    "layer": 3,
}

SHEEP = {
    "frames": [
        # frame 1
        " .oOoOo. \n"
        "( o    o )\n"
        "(  ~~~~~  )\n"
        "  /|  |\\ ",
        # frame 2
        " .oOoOo. \n"
        "( o    o )\n"
        "(  ~~~~~  )\n"
        "  _|  |_ ",
    ],
    "color_key": "SHEEP",
    "speed": 0.3,
    "layer": 3,
}

# ---------------------------------------------------------------------------
# Animals — left-facing
# ---------------------------------------------------------------------------

PIG_LEFT = {
    "frames": [
        "   ,---.  \n"
        "~( oo   ) \n"
        " (  =  )  \n"
        "  `---'   \n"
        " \\|  |\\  ",
        "   ,---.  \n"
        "~( oo   ) \n"
        " (  =  )  \n"
        "  `---'   \n"
        " _/    \\_ ",
    ],
    "color_key": "PIG",
    "speed": -0.4,
    "layer": 3,
}

DUCK_LEFT = {
    "frames": [
        "   __   \n"
        "<(oo)_  \n"
        "(______ )",
        "   __   \n"
        "<(oo)_  \n"
        "((__)___)",
    ],
    "color_key": "DUCK",
    "speed": -0.5,
    "layer": 3,
}

COW_LEFT = {
    "frames": [
        "   /\\ /\\   \n"
        "  (  oo )  \n"
        "oo--|==  |  \n"
        "   | /\\ |  \n"
        "    /    \\  ",
        "   /\\ /\\   \n"
        "  (  oo )  \n"
        "oo--|==  |  \n"
        "   |    \\|  \n"
        "    \\    |  ",
    ],
    "color_key": "COW",
    "speed": -0.3,
    "layer": 3,
}

HORSE_LEFT = {
    "frames": [
        "   ,###,   \n"
        "|<--( o  )  \n"
        " /------\\  \n"
        " /|    |\\  ",
        "   ,###,   \n"
        "|<--( o  )  \n"
        " /------\\  \n"
        " /\\    /\\  ",
    ],
    "color_key": "HORSE",
    "speed": -0.7,
    "layer": 3,
}

DONKEY_LEFT = {
    "frames": [
        "   /||\\  \n"
        "<--( uu )  \n"
        " /------\\ \n"
        " /|    |\\ ",
        "   /||\\  \n"
        "<--( uu )  \n"
        " /------\\ \n"
        " /\\    /\\ ",
    ],
    "color_key": "DONKEY",
    "speed": -0.35,
    "layer": 3,
}

CHICKEN_LEFT = {
    "frames": [
        "   ,v,  \n"
        "/-<( o )  \n"
        "    ) (  \n"
        "   (___)  ",
        "   ,v,  \n"
        "\\-<( o )  \n"
        "    ) (  \n"
        "   (___)  ",
    ],
    "color_key": "CHICKEN",
    "speed": -0.6,
    "layer": 3,
}

GOAT_LEFT = {
    "frames": [
        "  Y   Y  \n"
        "<( o o ) \n"
        " ( ~~~ ) \n"
        " /|  |\\ ",
        "  Y   Y  \n"
        "<( o o ) \n"
        " ( ~~~ ) \n"
        " _|  |_  ",
    ],
    "color_key": "GOAT",
    "speed": -0.45,
    "layer": 3,
}

RABBIT_LEFT = {
    "frames": [
        " /\\ /\\ \n"
        "<( . . )  \n"
        " ( --- )  \n"
        " \\|  |\\ ",
        " /\\ /\\ \n"
        "<( . . )  \n"
        " ( --- )  \n"
        " _/    \\_ ",
    ],
    "color_key": "RABBIT",
    "speed": -0.8,
    "layer": 3,
}

SHEEP_LEFT = {
    "frames": [
        " .oOoOo.  \n"
        "( o    o ) \n"
        "(  ~~~~~  )\n"
        "  /|  |\\ ",
        " .oOoOo.  \n"
        "( o    o ) \n"
        "(  ~~~~~  )\n"
        "  _|  |_  ",
    ],
    "color_key": "SHEEP",
    "speed": -0.3,
    "layer": 3,
}

# ---------------------------------------------------------------------------
# Vehicles & people
# ---------------------------------------------------------------------------

TRACTOR = {
    "frames": [
        "    ___________  \n"
        "   /  _________| \n"
        "  / /  [FARM]  | \n"
        " | /___________| \n"
        "  (O)         (O) ",
    ],
    "color_key": "TRACTOR",
    "speed": 0.8,
    "layer": 3,
}

TRACTOR_LEFT = {
    "frames": [
        "  ___________    \n"
        " |_________  \\   \n"
        " | [FARM]  \\ \\  \n"
        " |___________\\ | \n"
        " (O)         (O)  ",
    ],
    "color_key": "TRACTOR",
    "speed": -0.8,
    "layer": 3,
}

FARMER = {
    "frames": [
        # frame 1
        "  ___  \n"
        " [_|_] \n"
        "  }|{  \n"
        " /   \\ ",
        # frame 2
        "  ___  \n"
        " [_|_] \n"
        "  }|{  \n"
        " / | \\ ",
    ],
    "color_key": "FARMER",
    "speed": 0.5,
    "layer": 3,
}

FARMER_LEFT = {
    "frames": [
        "  ___  \n"
        " [_|_] \n"
        "  {|}  \n"
        " /   \\ ",
        "  ___  \n"
        " [_|_] \n"
        "  {|}  \n"
        " / | \\ ",
    ],
    "color_key": "FARMER",
    "speed": -0.5,
    "layer": 3,
}

# ---------------------------------------------------------------------------
# Spawn pool: (sprite_def, weight)
# Animals weight=3, tractor/farmer weight=1
# ---------------------------------------------------------------------------

SPAWN_POOL = [
    # right-moving
    (PIG,          3),
    (DUCK,         3),
    (COW,          3),
    (HORSE,        3),
    (DONKEY,       3),
    (CHICKEN,      3),
    (GOAT,         3),
    (RABBIT,       3),
    (SHEEP,        3),
    (TRACTOR,      1),
    (FARMER,       1),
    # left-moving
    (PIG_LEFT,     3),
    (DUCK_LEFT,    3),
    (COW_LEFT,     3),
    (HORSE_LEFT,   3),
    (DONKEY_LEFT,  3),
    (CHICKEN_LEFT, 3),
    (GOAT_LEFT,    3),
    (RABBIT_LEFT,  3),
    (SHEEP_LEFT,   3),
    (TRACTOR_LEFT, 1),
    (FARMER_LEFT,  1),
]
