import pgzrun
import random
from pgzero.builtins import *


TILE_SIZE = 64   # length of one tile, in pixels (from maps/README.md)
MAP_WIDTH = 60   # width of your map, in tiles
MAP_HEIGHT = 20  # height of your map, in tiles
SCALE = 0.5         # how many times bigger to draw everything

# Pygame Constants
WIDTH = TILE_SIZE * MAP_WIDTH * SCALE
HEIGHT = TILE_SIZE * MAP_HEIGHT * SCALE
TITLE = "Platformer"

level = load_tile_map("platformer_map.tmx", scale=SCALE)
ground = level["ground"] # I labeled this differently, I used it as any surface that you can land on
walls = level["walls"]
hazards = level["hazards"]
collectables = level["collectables"]
# Index:
# 0: idle; 1: walk; 2: jump; 3: Death;
playersprites = [Sprite("tomato", frame_width=32, frame_height=32, row=0, frames=2, fps=1),
                Sprite("tomato", frame_width=32, frame_height=32, row=0, frames=5, fps=5),
                Sprite("tomato", frame_width=32, frame_height=32, row=1, frames=8, fps=5),
                Sprite("tomato", frame_width=32, frame_height=32, row=3, frames=11, fps=5, loop=False)]
tomato = Actor(playersprites[0], collision_rect=(20, 30), scale=2, flip_h=True)

inAir = False
gravity = 1
moving_left = False
moving_right = False

def start():
    tomato.midbottom = (96, 544)
    tomato.velocity_x = 5
    tomato.velocity_y = 0
    tomato.on_ground = False

    collectables = level["collectables"]


def draw():
    if game.state == "playing":
        screen.clear()
        screen.fill("skyblue")
        level.draw()
        tomato.draw()
        screen.draw.text(f"Score: {int(game.score)}", midtop=(WIDTH // 2, 0), fontsize=36)
    if game.state == "lost":
        screen.clear()
        screen.fill("skyblue")
        level.draw()
        screen.draw.text("Game Over!", midtop=(WIDTH // 2, HEIGHT // 2), fontsize=46, color="red")
        tomato.draw()
    if game.state == "won":
        screen.draw.text("You Win!", midtop=(WIDTH // 2, HEIGHT // 2), fontsize=46, color="green")        


def update():

    if game.state != "playing":
        return
    
    if keyboard.LEFT and tomato.left > 0:
        tomato.x -= tomato.velocity_x
        tomato.sprite = playersprites[1]
        tomato.flip_h = False
        collision_index_walls = tomato.collidelist(walls)
        collision_index_ground = tomato.collidelist(ground)
        if collision_index_walls != -1:
            tomato.left = walls[collision_index_walls].right
        if collision_index_ground != -1:
            tomato.left = ground[collision_index_ground].right
    elif keyboard.right:
        tomato.x += tomato.velocity_x
        tomato.sprite = playersprites[1]
        tomato.flip_h = True
        collision_index_walls = tomato.collidelist(walls)
        collision_index_ground = tomato.collidelist(ground)
        if collision_index_walls != -1:
            tomato.right = walls[collision_index_walls].left
        if collision_index_ground != -1:
            tomato.right = ground[collision_index_ground].left
    else:
        tomato.sprite = playersprites[0]
    tomato.on_ground = False
    tomato.velocity_y += gravity
    tomato.y += tomato.velocity_y
    collision_index_ground = tomato.collidelist(ground)
    if collision_index_ground != -1:
        if tomato.velocity_y > 0:
            tomato.bottom = ground[collision_index_ground].top
            tomato.on_ground = True
        if tomato.velocity_y < 0:
            tomato.top = ground[collision_index_ground].bottom
            tomato.on_ground = True
        tomato.velocity_y = 0

    collision_index_collectables = tomato.collidelist(collectables)
    if collision_index_collectables != -1:
        collectables.pop(collision_index_collectables)
        game.score += 1

    collision_index_hazards = tomato.collidelist(hazards)
    if collision_index_hazards != -1:
        tomato.sprite = playersprites[3]
        game.lose(5)
    
    if tomato.left > WIDTH:
        game.win()




def on_key_down(key):
    if tomato.on_ground:
        if key == keys.UP:
            tomato.velocity_y = -18

pgzrun.go()