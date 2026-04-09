# sprites.py — ASCII art sprite definitions for asciifarm

# Each sprite definition:
# {
#   "frames": [str, ...],    multi-line ASCII string per animation frame
#   "color_key": str,        key into COLOR_KEYS
#   "speed": float,          cols/tick, negative = moves left
#   "layer": int,            z-order (higher = drawn on top)
#   "ground_offset": int,    rows above ground line (0 = sits on ground)
# }

# ---------------------------------------------------------------------------
# Background / static elements
# ---------------------------------------------------------------------------

SUN = {
    "frames": [
        " \\|/\n -O-\n /|\\ ",
    ],
    "color_key": "SUN",
    "speed": 0,
    "layer": 0,
    "ground_offset": 0,  # positioned absolutely by engine
}

CLOUD_1 = {
    "frames": [
        "  ___  \n (   ) \n  ---  ",
    ],
    "color_key": "CLOUD",
    "speed": -0.3,
    "layer": 0,
    "ground_offset": 0,
}

CLOUD_2 = {
    "frames": [
        " _____  \n(     ) \n -----  ",
    ],
    "color_key": "CLOUD",
    "speed": -0.2,
    "layer": 0,
    "ground_offset": 0,
}

BARN = {
    "frames": [
        (
            "      /\\\n"
            "     /  \\\n"
            "    / /\\ \\\n"
            "   /_/  \\_\\\n"
            "  |  ____  |\n"
            "  | | [] | |\n"
            "  | |____| |\n"
            "  |________|\n"
        ),
    ],
    "color_key": "BARN",
    "speed": 0,
    "layer": 1,
    "ground_offset": 0,
}

HAY_BALE = {
    "frames": [
        " ,------,\n |{@@@@}|\n '------'",
    ],
    "color_key": "HAY",
    "speed": 0,
    "layer": 1,
    "ground_offset": 0,
}

# ---------------------------------------------------------------------------
# Animals
# ---------------------------------------------------------------------------

PIG = {
    "frames": [
        "  ,--,\n ( oo)--,\n  )__(",
        "  ,--,\n ( oo)--,\n (____)",
    ],
    "color_key": "ANIMAL",
    "speed": 0.4,
    "layer": 3,
    "ground_offset": 0,
}

PIG_LEFT = {
    "frames": [
        "  ,--,\n,--( oo)\n )__(  ",
        "  ,--,\n,--( oo)\n(____)  ",
    ],
    "color_key": "ANIMAL",
    "speed": -0.4,
    "layer": 3,
    "ground_offset": 0,
}

DUCK = {
    "frames": [
        "  __\n >(o)>",
        "  __\n >(o)~",
    ],
    "color_key": "DUCK",
    "speed": 0.5,
    "layer": 3,
    "ground_offset": 0,
}

DUCK_LEFT = {
    "frames": [
        "  __\n<(o)<",
        "  __\n~(o)<",
    ],
    "color_key": "DUCK",
    "speed": -0.5,
    "layer": 3,
    "ground_offset": 0,
}

COW = {
    "frames": [
        "  __n__\n /o   o\\\n( _moo_)\n /| | |\\",
        "  __n__\n /o   o\\\n( _moo_)\n |/ | |/ ",
    ],
    "color_key": "COW",
    "speed": 0.3,
    "layer": 3,
    "ground_offset": 0,
}

COW_LEFT = {
    "frames": [
        "  __n__\n /o   o\\\n(_moo_ )\n /| | |\\",
        "  __n__\n /o   o\\\n(_moo_ )\n \\| | |\\",
    ],
    "color_key": "COW",
    "speed": -0.3,
    "layer": 3,
    "ground_offset": 0,
}

HORSE = {
    "frames": [
        "   ___\n  (o o)--\n  /(_)\\\n  | | |",
        "   ___\n  (o o)--\n  /(_)\\\n  || ||",
    ],
    "color_key": "HORSE",
    "speed": 0.7,
    "layer": 3,
    "ground_offset": 0,
}

HORSE_LEFT = {
    "frames": [
        "   ___\n  --(o o)\n  /(_)\\\n  | | |",
        "   ___\n  --(o o)\n  /(_)\\\n  || ||",
    ],
    "color_key": "HORSE",
    "speed": -0.7,
    "layer": 3,
    "ground_offset": 0,
}

DONKEY = {
    "frames": [
        "  __  \n (uu)--\n /(  )\\\n  || ||",
        "  __  \n (uu)--\n /(  )\\\n  | | |",
    ],
    "color_key": "DONKEY",
    "speed": 0.35,
    "layer": 3,
    "ground_offset": 0,
}

DONKEY_LEFT = {
    "frames": [
        "   __  \n --(uu)\n /(  )\\\n || ||",
        "   __  \n --(uu)\n /(  )\\\n  | | |",
    ],
    "color_key": "DONKEY",
    "speed": -0.35,
    "layer": 3,
    "ground_offset": 0,
}

CHICKEN = {
    "frames": [
        " _\n>b>",
        " _\n>B>",
    ],
    "color_key": "CHICKEN",
    "speed": 0.6,
    "layer": 3,
    "ground_offset": 0,
}

CHICKEN_LEFT = {
    "frames": [
        " _\n<d<",
        " _\n<D<",
    ],
    "color_key": "CHICKEN",
    "speed": -0.6,
    "layer": 3,
    "ground_offset": 0,
}

GOAT = {
    "frames": [
        "  (  )\n /oo\\--\n  |  |",
        "  (  )\n /oo\\--\n  || |",
    ],
    "color_key": "ANIMAL",
    "speed": 0.45,
    "layer": 3,
    "ground_offset": 0,
}

GOAT_LEFT = {
    "frames": [
        "  (  )\n --/oo\\\n  |  |",
        "  (  )\n --/oo\\\n  | ||",
    ],
    "color_key": "ANIMAL",
    "speed": -0.45,
    "layer": 3,
    "ground_offset": 0,
}

RABBIT = {
    "frames": [
        "(\\(\\\n(='.')",
        "(/(/\n(='.')",
    ],
    "color_key": "ANIMAL",
    "speed": 0.8,
    "layer": 3,
    "ground_offset": 0,
}

RABBIT_LEFT = {
    "frames": [
        " /)/)\n(.'.')",
        " \\)\\\\\n(.'.')",
    ],
    "color_key": "ANIMAL",
    "speed": -0.8,
    "layer": 3,
    "ground_offset": 0,
}

SHEEP = {
    "frames": [
        " (o)(o)\n( _mm_ )\n  |  |",
        " (o)(o)\n( _mm_ )\n  || |",
    ],
    "color_key": "SHEEP",
    "speed": 0.3,
    "layer": 3,
    "ground_offset": 0,
}

SHEEP_LEFT = {
    "frames": [
        " (o)(o)\n( _mm_ )\n  |  |",
        " (o)(o)\n( _mm_ )\n  | ||",
    ],
    "color_key": "SHEEP",
    "speed": -0.3,
    "layer": 3,
    "ground_offset": 0,
}

# ---------------------------------------------------------------------------
# Vehicles & people
# ---------------------------------------------------------------------------

TRACTOR = {
    "frames": [
        " __________\n/|_________|>\n|_O_____O__|",
    ],
    "color_key": "TRACTOR",
    "speed": 0.8,
    "layer": 3,
    "ground_offset": 0,
}

TRACTOR_LEFT = {
    "frames": [
        " __________\n<|_________|\\\n|__O_____O_|",
    ],
    "color_key": "TRACTOR",
    "speed": -0.8,
    "layer": 3,
    "ground_offset": 0,
}

FARMER = {
    "frames": [
        " \\o/\n  |\n / \\",
        " \\o/\n  |\n/ | ",
    ],
    "color_key": "FARMER",
    "speed": 0.5,
    "layer": 3,
    "ground_offset": 0,
}

FARMER_LEFT = {
    "frames": [
        " \\o/\n  |\n / \\",
        " \\o/\n  |\n | \\",
    ],
    "color_key": "FARMER",
    "speed": -0.5,
    "layer": 3,
    "ground_offset": 0,
}

# ---------------------------------------------------------------------------
# Spawn pool (type, weight)
# Animals have weight 3 each; tractor/farmer weight 1
# ---------------------------------------------------------------------------

SPAWN_POOL = [
    # right-moving
    (PIG,     3),
    (DUCK,    3),
    (COW,     3),
    (HORSE,   3),
    (DONKEY,  3),
    (CHICKEN, 3),
    (GOAT,    3),
    (RABBIT,  3),
    (SHEEP,   3),
    (TRACTOR, 1),
    (FARMER,  1),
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
