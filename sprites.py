# sprites.py — ASCII art sprite definitions for asciifarm
#
# Convention for moving sprites:
#   RIGHT-facing (positive speed): head on RIGHT, tail on LEFT
#   LEFT-facing  (negative speed): head on LEFT,  tail on RIGHT
#   All animals are TRUE SIDE PROFILES — one eye, elongated body.
#
# Frame 1 = legs spread (stride open)
# Frame 2 = legs together (stride closed)

# ---------------------------------------------------------------------------
# Background / static elements
# ---------------------------------------------------------------------------

SUN = {
    "frames": [
        " \\|/ \n"
        "--O--\n"
        " /|\\ ",
    ],
    "color_key": "SUN",
    "speed": 0,
    "layer": 0,
}

CLOUD_1 = {
    "frames": [
        "   _____     \n"
        " _(     )_   \n"
        "(___________)",
    ],
    "color_key": "CLOUD",
    "speed": -0.3,
    "layer": 0,
}

CLOUD_2 = {
    "frames": [
        "  __  ___       \n"
        " (  )(   )___   \n"
        "(_____________) ",
    ],
    "color_key": "CLOUD",
    "speed": -0.18,
    "layer": 0,
}

CLOUD_3 = {
    "frames": [
        "    _____         \n"
        " __(     )__      \n"
        "(_____________)   ",
    ],
    "color_key": "CLOUD",
    "speed": -0.25,
    "layer": 0,
}

# Big barn — 16 lines tall, ~33 chars wide
BARN = {
    "frames": [
        "               /\\\n"
        "              /  \\\n"
        "             /    \\\n"
        "            /  /\\  \\\n"
        "           /  /  \\  \\\n"
        "          /  / ## \\  \\\n"
        "         /__/  ##  \\__\\\n"
        "        |   |  ##  |   |\n"
        "    ____|   |      |   |____\n"
        "   /    |   |  __  |   |    \\\n"
        "  / [H] |   | |  | |   | [H] \\\n"
        " /  [H] |   | |  | |   | [H]  \\\n"
        "|   [H] |   | |  | |   | [H]   |\n"
        "|       |   | |  | |   |       |\n"
        "|       |   | |__| |   |       |\n"
        "|_______|___|______|___|_______|\n",
    ],
    "color_key": "BARN",
    "speed": 0,
    "layer": 1,
}

HAY_BALE = {
    "frames": [
        "  ,------,  \n"
        " / ~~~~~~ \\ \n"
        "|  ~~~~~~  |\n"
        "|  ~~~~~~  |\n"
        " \\ ~~~~~~ / \n"
        "  `------'  ",
    ],
    "color_key": "HAY",
    "speed": 0,
    "layer": 1,
}

TREE = {
    "frames": [
        "    /\\\n"
        "   /##\\\n"
        "  /####\\\n"
        " /######\\\n"
        "   |  |  \n"
        "   |  |  ",
    ],
    "color_key": "TREE",
    "speed": 0,
    "layer": 1,
}

BIRD = {
    "frames": [
        "v   v",
        "V   V",
    ],
    "color_key": "BIRD",
    "speed": -0.6,
    "layer": 0,
}

# ---------------------------------------------------------------------------
# PIG  — fat round body, curly tail ~  at rear, flat snout ==> at front
# ---------------------------------------------------------------------------

PIG = {
    "frames": [
        # frame 1 — legs spread
        "  (~)  ,-----.\n"
        "   \\  / o     \\==>\n"
        "    \\/  \\___/ \n"
        " ___|_________|___\n"
        "  /|    ||    |\\  ",
        # frame 2 — legs together
        "  (~)  ,-----.\n"
        "   \\  / o     \\==>\n"
        "    \\/  \\___/ \n"
        " ___|_________|___\n"
        "  ||    ||    ||  ",
    ],
    "color_key": "PIG",
    "speed": 0.4,
    "layer": 3,
}

PIG_LEFT = {
    "frames": [
        # frame 1
        "   ,-----.  (~)\n"
        "<==/ o    \\  /  \n"
        "    \\___/  \\/  \n"
        " ___|_________|___\n"
        "  /|    ||    |\\  ",
        # frame 2
        "   ,-----.  (~)\n"
        "<==/ o    \\  /  \n"
        "    \\___/  \\/  \n"
        " ___|_________|___\n"
        "  ||    ||    ||  ",
    ],
    "color_key": "PIG",
    "speed": -0.4,
    "layer": 3,
}

# ---------------------------------------------------------------------------
# COW  — one horn /  on head, rectangular body, udder oo below belly
# ---------------------------------------------------------------------------

COW = {
    "frames": [
        # frame 1 — stride open
        "              /\n"
        "     ,-------' \n"
        "    / o  |     \n"
        ",--/-----|-------.\n"
        "| (*) .  |  oo  |\n"
        "|_________|______|\n"
        " /|    /|  ||   || ",
        # frame 2 — stride closed
        "              /\n"
        "     ,-------' \n"
        "    / o  |     \n"
        ",--/-----|-------.\n"
        "| (*) .  |  oo  |\n"
        "|_________|______|\n"
        " ||    ||  /|   /| ",
    ],
    "color_key": "COW",
    "speed": 0.3,
    "layer": 3,
}

COW_LEFT = {
    "frames": [
        # frame 1
        "\\              \n"
        " '-------.     \n"
        "     |  o \\    \n"
        ".-------|-----\\--,\n"
        "|  oo  |  . (*) |\n"
        "|_______|________|  \n"
        " ||   ||  |\\    |\\ ",
        # frame 2
        "\\              \n"
        " '-------.     \n"
        "     |  o \\    \n"
        ".-------|-----\\--,\n"
        "|  oo  |  . (*) |\n"
        "|_______|________|  \n"
        " /|   /|  ||    || ",
    ],
    "color_key": "COW",
    "speed": -0.3,
    "layer": 3,
}

# ---------------------------------------------------------------------------
# HORSE  — elegant, flowing mane ### at neck, long legs, tail } at rear
# ---------------------------------------------------------------------------

HORSE = {
    "frames": [
        # frame 1 — stride open
        "}    ,####.\n"
        "}   / o    \\\n"
        "}--/   `---.\\\n"
        "|  /----------\\\n"
        "`-'            |\n"
        "   /|    /|   |\n"
        "  / |   / |   /",
        # frame 2 — stride closed
        "}    ,####.\n"
        "}   / o    \\\n"
        "}--/   `---.\\\n"
        "|  /----------\\\n"
        "`-'            |\n"
        "   ||    ||   |\n"
        "   ||    ||   |",
    ],
    "color_key": "HORSE",
    "speed": 0.7,
    "layer": 3,
}

HORSE_LEFT = {
    "frames": [
        # frame 1
        "  .####,    {\n"
        " /  o   \\   {\n"
        "/.'---.  \\--{\n"
        "/----------\\  |\n"
        "|            '-'\n"
        "|   |\\    |\\   \n"
        "\\   | \\   | \\  ",
        # frame 2
        "  .####,    {\n"
        " /  o   \\   {\n"
        "/.'---.  \\--{\n"
        "/----------\\  |\n"
        "|            '-'\n"
        "|   ||    ||   \n"
        "|   ||    ||   ",
    ],
    "color_key": "HORSE",
    "speed": -0.7,
    "layer": 3,
}

# ---------------------------------------------------------------------------
# DONKEY  — like horse but stockier, LARGE upright ears /| |\
# ---------------------------------------------------------------------------

DONKEY = {
    "frames": [
        # frame 1 — stride open
        "}  /|  |\\\n"
        "} / |  | \\\n"
        "}-'  \\ / `-.\n"
        "|  /--o-----\\\n"
        "`-'  /-------|\n"
        "   /|    /|  |\n"
        "  / |   / |  /",
        # frame 2 — stride closed
        "}  /|  |\\\n"
        "} / |  | \\\n"
        "}-'  \\ / `-.\n"
        "|  /--o-----\\\n"
        "`-'  /-------|\n"
        "   ||    ||  |\n"
        "   ||    ||  |",
    ],
    "color_key": "DONKEY",
    "speed": 0.35,
    "layer": 3,
}

DONKEY_LEFT = {
    "frames": [
        # frame 1
        "   /|  |\\ {\n"
        "  / |  | \\{\n"
        " .-' \\ / '-{\n"
        " /-----o--\\  |\n"
        " |-------\\  '-'\n"
        " |  |\\    |\\   \n"
        " \\  | \\   | \\  ",
        # frame 2
        "   /|  |\\ {\n"
        "  / |  | \\{\n"
        " .-' \\ / '-{\n"
        " /-----o--\\  |\n"
        " |-------\\  '-'\n"
        " |  ||    ||   \n"
        " |  ||    ||   ",
    ],
    "color_key": "DONKEY",
    "speed": -0.35,
    "layer": 3,
}

# ---------------------------------------------------------------------------
# SHEEP  — fluffy woolly body with oOo texture, small head, stubby legs
# ---------------------------------------------------------------------------

SHEEP = {
    "frames": [
        # frame 1
        "  ,oOoOoOoOo.\n"
        " /oOo  o  oOo\\\n"
        "|oOoOoOoOoOoOo|\n"
        " \\oOoOoOoOoOo/\n"
        "   /|  ||  |\\ ",
        # frame 2
        "  ,oOoOoOoOo.\n"
        " /oOo  o  oOo\\\n"
        "|oOoOoOoOoOoOo|\n"
        " \\oOoOoOoOoOo/\n"
        "   ||  ||  || ",
    ],
    "color_key": "SHEEP",
    "speed": 0.3,
    "layer": 3,
}

SHEEP_LEFT = {
    "frames": [
        # frame 1
        "  ,oOoOoOoOo.\n"
        " /oOo  o  oOo\\\n"
        "|oOoOoOoOoOoOo|\n"
        " \\oOoOoOoOoOo/\n"
        "   /|  ||  |\\ ",
        # frame 2
        "  ,oOoOoOoOo.\n"
        " /oOo  o  oOo\\\n"
        "|oOoOoOoOoOoOo|\n"
        " \\oOoOoOoOoOo/\n"
        "   ||  ||  || ",
    ],
    "color_key": "SHEEP",
    "speed": -0.3,
    "layer": 3,
}

# ---------------------------------------------------------------------------
# GOAT  — horns / \ on head, beard ~ at chin, wiry body
# ---------------------------------------------------------------------------

GOAT = {
    "frames": [
        # frame 1
        "   / \\\n"
        "  /   \\ ,--.\n"
        " /  ,-( o  )>\n"
        "/ ,-'   \\--'~\n"
        "|/  ,------. \n"
        "   /|     |\\ ",
        # frame 2
        "   / \\\n"
        "  /   \\ ,--.\n"
        " /  ,-( o  )>\n"
        "/ ,-'   \\--'~\n"
        "|/  ,------. \n"
        "   ||     || ",
    ],
    "color_key": "GOAT",
    "speed": 0.45,
    "layer": 3,
}

GOAT_LEFT = {
    "frames": [
        # frame 1
        "   / \\\n"
        "  /   \\ ,--.\n"
        "<( o  )-,  \\\n"
        "~'--/   '-. \\\n"
        "  .------,  \\|\n"
        "   /|     |\\ ",
        # frame 2
        "   / \\\n"
        "  /   \\ ,--.\n"
        "<( o  )-,  \\\n"
        "~'--/   '-. \\\n"
        "  .------,  \\|\n"
        "   ||     || ",
    ],
    "color_key": "GOAT",
    "speed": -0.45,
    "layer": 3,
}

# ---------------------------------------------------------------------------
# RABBIT  — tall upright ears at head end, round body, tiny tail * at rear
# ---------------------------------------------------------------------------

RABBIT = {
    "frames": [
        # frame 1
        "          /\\\n"
        "         |  |\n"
        "  ,______|  |\n"
        " /  o        \\\n"
        "*  (_________)\n"
        "   /|      |\\ ",
        # frame 2
        "          /\\\n"
        "         |  |\n"
        "  ,______|  |\n"
        " /  o        \\\n"
        "*  (_________)\n"
        "   ||      || ",
    ],
    "color_key": "RABBIT",
    "speed": 0.8,
    "layer": 3,
}

RABBIT_LEFT = {
    "frames": [
        # frame 1
        " /\\          \n"
        "|  |         \n"
        "|  |______.  \n"
        "/        o  \\\n"
        "(_________)  *\n"
        "  /|      |\\ ",
        # frame 2
        " /\\          \n"
        "|  |         \n"
        "|  |______.  \n"
        "/        o  \\\n"
        "(_________)  *\n"
        "  ||      || ",
    ],
    "color_key": "RABBIT",
    "speed": -0.8,
    "layer": 3,
}

# ---------------------------------------------------------------------------
# CHICKEN  — comb ^^^ on head, pointed beak > forward, round body, thin legs
# ---------------------------------------------------------------------------

CHICKEN = {
    "frames": [
        # frame 1
        "    ,^^\n"
        "  ,(  o>\n"
        " / \\_/ \n"
        "(  ,---.\n"
        " \\/    |\n"
        "  |   / ",
        # frame 2
        "    ,^^\n"
        "  ,(  o>\n"
        " / \\_/ \n"
        "(  ,---.\n"
        " \\/    |\n"
        "  |\\  / ",
    ],
    "color_key": "CHICKEN",
    "speed": 0.6,
    "layer": 3,
}

CHICKEN_LEFT = {
    "frames": [
        # frame 1
        "^^,    \n"
        "<o  ),  \n"
        " \\_/ \\ \n"
        ".---.  )\n"
        "|    \\/ \n"
        " \\   |  ",
        # frame 2
        "^^,    \n"
        "<o  ),  \n"
        " \\_/ \\ \n"
        ".---.  )\n"
        "|    \\/ \n"
        " \\  /|  ",
    ],
    "color_key": "CHICKEN",
    "speed": -0.6,
    "layer": 3,
}

# ---------------------------------------------------------------------------
# DUCK  — flat bill ==> forward, round body, stubby tail at rear
# ---------------------------------------------------------------------------

DUCK = {
    "frames": [
        # frame 1
        "  ,__\n"
        " / o ==>\n"
        "(  ____) ,~\n"
        " \\______/\n"
        "  || |/   ",
        # frame 2
        "  ,__\n"
        " / o ==>\n"
        "(  ____) ,~\n"
        " \\______/\n"
        "  |/ ||   ",
    ],
    "color_key": "DUCK",
    "speed": 0.5,
    "layer": 3,
}

DUCK_LEFT = {
    "frames": [
        # frame 1
        "   __,  \n"
        "<== o \\  \n"
        "~, (____) \n"
        " \\______/ \n"
        "  \\| ||   ",
        # frame 2
        "   __,  \n"
        "<== o \\  \n"
        "~, (____) \n"
        " \\______/ \n"
        "  || \\|   ",
    ],
    "color_key": "DUCK",
    "speed": -0.5,
    "layer": 3,
}

# ---------------------------------------------------------------------------
# TRACTOR  — large rear wheel (O), small front wheel (o), cab + hood
# ---------------------------------------------------------------------------

TRACTOR = {
    "frames": [
        "        ________\n"
        "  _____|   __   |\n"
        " /  |  |  |  |  |\n"
        "/   |__|__|__|___\\\n"
        "|  [=============]|\n"
        " \\_(O)___________(o)",
    ],
    "color_key": "TRACTOR",
    "speed": 0.8,
    "layer": 3,
}

TRACTOR_LEFT = {
    "frames": [
        "  ________        \n"
        " |   __   |_____  \n"
        " |  |  |  |  |  \\ \n"
        " /__|__|__|__|   \\  \n"
        "|[=============]  |\n"
        "(o)___________(O)_/ ",
    ],
    "color_key": "TRACTOR",
    "speed": -0.8,
    "layer": 3,
}

# ---------------------------------------------------------------------------
# FARMER  — hat, overalls, walking motion
# ---------------------------------------------------------------------------

FARMER = {
    "frames": [
        # frame 1
        "   ____\n"
        "  ( .. )\n"
        "  \\|  |\n"
        "   |  |\n"
        "  /|  \\\n"
        " / |   \\",
        # frame 2
        "   ____\n"
        "  ( .. )\n"
        "   |\\  |\n"
        "   |  |\n"
        "   |  /|\n"
        "  /  / |",
    ],
    "color_key": "FARMER",
    "speed": 0.5,
    "layer": 3,
}

FARMER_LEFT = {
    "frames": [
        # frame 1
        "  ____  \n"
        " ( .. ) \n"
        " |  |/  \n"
        " |  |   \n"
        " /  |\\  \n"
        "/   |  \\ ",
        # frame 2
        "  ____  \n"
        " ( .. ) \n"
        " |  /|  \n"
        " |  |   \n"
        " |\\  |  \n"
        " | \\  \\ ",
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
