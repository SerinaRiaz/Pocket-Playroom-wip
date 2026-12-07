"""
Pocket Playroom - shared settings

On your laptop: run this as-is, it opens a normal window.
On the Pi: set the environment variable RUNNING_ON_PI=1 before running,
e.g.  RUNNING_ON_PI=1 python3 main.py
This switches Pygame to draw fullscreen to the framebuffer instead of
a windowed view, which is what you want on the 3.5" screen.
"""

import os

RUNNING_ON_PI = os.environ.get("RUNNING_ON_PI") == "1"

# Your 3.5" RPi screen is almost certainly 480x320.
# If yours turns out to be a different resolution, change these two numbers
# and everything else (buttons, layout) scales off them automatically.
SCREEN_WIDTH = 480
SCREEN_HEIGHT = 320
FPS = 60

# --- Cozy / kawaii pastel palette ---
COLOR_BG = (255, 235, 244)        # soft pink background
COLOR_BG_ALT = (232, 244, 255)    # soft blue, for variety between screens
COLOR_PRIMARY = (255, 143, 171)   # bubblegum pink (buttons, accents)
COLOR_PRIMARY_DARK = (219, 100, 129)  # pressed/shadow state
COLOR_TEXT = (90, 60, 70)         # warm dark brown-pink, easier to read than pure black
COLOR_WHITE = (255, 255, 255)
COLOR_ACCENT = (255, 209, 102)    # soft yellow, for highlights/stars/highscore

FONT_NAME = None  # None = Pygame's default font; swap in a .ttf path later for a cuter font

# The list of mini games in the collection.
# Add more entries here as you build new games - the game-select screen
# reads this list automatically, you won't need to touch that screen's code.
GAMES = [
    {
        "id": "runner",
        "name": "Cat Runner",
        "subtitle": "Jump the obstacles!",
    },
    # {
    #     "id": "flappy",
    #     "name": "Flappy",
    #     "subtitle": "Flap flap flap!",
    # },
]

# Playable characters. "image" points to the sprite in assets/.
CHARACTERS = [
    {"id": "apple", "name": "Apple", "image": "char_apple.png"},
    {"id": "strawberry", "name": "Strawberry", "image": "char_strawberry.png"},
    {"id": "tomato", "name": "Tomato", "image": "char_tomato.png"},
]
