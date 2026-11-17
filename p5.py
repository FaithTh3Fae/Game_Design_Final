import pgzero
import random
from pgzero.builtins import *


TILE_SIZE = 18   # length of one tile, in pixels (from maps/README.md)
MAP_WIDTH = 30   # width of your map, in tiles
MAP_HEIGHT = 20  # height of your map, in tiles
SCALE = 2         # how many times bigger to draw everything

# Pygame Constants
WIDTH = TILE_SIZE * MAP_WIDTH * SCALE
HEIGHT = TILE_SIZE * MAP_HEIGHT * SCALE
TITLE = "Platformer"

level = load_tile_map("platformer_map.tmx", scale=SCALE)
ground = level["ground"]
walls = level["walls"]
hazards = level["hazards"]
collectables = level["collectables"]
platforms = level["platforms"]
# Index:
# 0: idle; 1: walk; 2: jump; 3: Death;
playersprites = [Sprite("tomato", frame_width=32, frame_height=32, row=0, frames=2, fps=1),
                Sprite("tomato", frame_width=32, frame_height=32, row=0, frames=5, fps=5),
                Sprite("tomato", frame_width=32, frame_height=32, row=1, frames=8, fps=5),
                Sprite("tomato", frame_width=32, frame_height=32, row=3, frames=11, fps=5)]
tomato = Actor(playersprites[0])


def start():
    pass

def draw():
    level.draw()

def update():
    pass

pgzrun.go()