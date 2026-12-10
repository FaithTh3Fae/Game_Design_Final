from pgzero.clock import schedule_interval
from pgzero.tilemaps import Tile
import pgzrun
from pgzero.builtins import *
import copy

TILE_SIZE = 16
MAP_WIDTH = 70
MAP_HEIGHT = 70
SCALE = 7

WIDTH = 1920
HEIGHT = 1080
FULLSCREEN = True

# 0 = falling; 1 = landing; 2 = idle; 3 = Disapear; 4 = reappear
player_sprites = [
    Sprite("ball", frame_width=32, frame_height=32, row=0, frames=4, fps=4, loop=False),
    Sprite("ball", frame_width=32, frame_height=32, row=1, frames=4, fps=16, loop=False),
    Sprite("ball", frame_width=32, frame_height=32, row=2, frames=1, fps=2, loop=False),
    Sprite("ball", frame_width=32, frame_height=32, row=3, frames=5, fps=10, loop=False),
    Sprite("ball", frame_width=32, frame_height=32, row=4, frames=5, fps=10, loop=False),
]
fall_particles_sprites = Sprite("fall_particles", frame_width=32, frame_height=32, row=0, frames=4, fps=6)
wall_particles_sprites = Sprite("wall_particles", frame_width=16, frame_height=16, row=0, frames=4, fps=6, loop=False)

player = Actor(player_sprites[2], scale=2)
fall_particles = Actor(fall_particles_sprites, scale=3)
wall_particles = []
maps_index = 0
maps = ["tutorial.tmx", "level1.tmx", "Level2.tmx", "level3.tmx"]
level = load_tile_map(maps[maps_index], scale=7)
background = level["background"]
winhole = level["winhole"]
collectables = level["collectables"]
walls = level["walls"]
hazards = level["Hazards"]
removeable_walls = level["removeable_walls"]
doors = level["doors"]
starts_x = [12, 38, 36, 12]
starts_y = [16, 38, 12, 13]
phase_cords = [(13, 26), (14, 39), (42, 35), (39, 21)]
fall_cords = [(11, 12), (38, 48), (21, 40), (30, 41)]
smash_cords = [(25, 49), (24, 24), (48, 50), (9, 40)]
foresight_cords = [(0, 0), (0, 0), (36, 16), (30, 21)]
key_cords = [(0, 0), (22, 15), (48, 13), (31, 48)]
doors_pos = {
    0: [(0, 0)],
    1: [(29, 23), (29, 24)],
    2: [(35, 54), (36, 54), (37, 54)],
    3: [(31, 12), (31, 13), (31, 14), (39, 12), (39, 13), (39, 14)],
}
current_door_pos = []
doors_index = 0
phasing_seconds = 0

gravity = 0.5
smash_ability = False
fall_speed_ability = False
phase_ability = False
foresight_ability = False
foresighting = False
phasing = False
inAir = False
item_collect = False
key_gotten = False
fastfall = False
dash = False
camTranslation = 0
time = 0.0


pop_up_box = Rect(600, HEIGHT - 270, 800, 200)
pop_up_text = {
    "air control": [
        "You got the Air Control ability!",
        "With this ability you can press UP to fall a lot slower in air.",
        "Additionally, you can press DOWN to go twice as fast when falling.",
    ],
    "phase": [
        "You got the Phase ability!",
        "With this ability you can phase through any stationary hazards by pressing Left Shift.",
    ],
    "smash": [
        "You got the SMASH ability!",
        "With this ability you can SMASH through breakable walls when fast falling.",
    ],
    "foresight": ["You got the Foresight ability!", "By pressing Left Control you can see further ahead."],
    "key": ["You got a key! A door should now be open."],
}
current_line = []
line_index = 0
in_window = False


def start():
    global \
        level, \
        background, \
        winhole, \
        collectables, \
        walls, \
        hazards, \
        removeable_walls, \
        gravity, \
        momentum, \
        smash_ability, \
        fall_speed_ability, \
        phase_ability, \
        phasing, \
        inAir, \
        item_collect, \
        line_index, \
        current_line, \
        in_window, \
        key_gotten, \
        doors, \
        maps_index, \
        doors_index, \
        current_door_pos, \
        foresight_ability, \
        current_dash_blocks, \
        dash_blocks_index, \
        foresighting, \
        phasing_seconds, \
        WIDTH, \
        HEIGHT, \
        camTranslation, \
        i

    # to reset when game restarts
    if maps_index not in range(len(maps)):
        maps_index = 0
        game.state = "Win!"
    level = load_tile_map(maps[maps_index], scale=7)
    background = level["background"]
    winhole = level["winhole"]
    collectables = level["collectables"]
    walls = level["walls"]
    hazards = level["Hazards"]
    removeable_walls = level["removeable_walls"]
    doors = level["doors"]
    camTranslation = 0

    player.pos = level.map_to_pos(starts_x[maps_index], starts_y[maps_index])
    wall_particles = []
    for wall_particle in wall_particles:
        wall_particle.pos = level.map_to_pos(0, 0)
        wall_particle.isShowing = False
        wall_particle.velocity_y = 0
    player.velocity_x = 0
    player.velocity_y = 0
    player.scale = 2.0

    gravity = 0.5

    smash_ability = False
    fall_speed_ability = False
    phase_ability = False
    foresight_ability = False
    foresighting = False
    phasing = False
    inAir = False
    item_collect = False
    key_gotten = False

    WIDTH = 1920
    HEIGHT = 1080
    music.play("a_part_falling_ultrakill")
    music.set_volume(0.1)

    current_line = []
    line_index = 0
    in_window = False
    current_door_pos = []
    doors_index = 0
    current_dash_blocks = []
    dash_blocks_index = 0
    phasing_seconds = 0


def draw():
    match game.state:
        case "playing":
            screen.clear()
            level.draw()
            draw_list(wall_particles)
            if inAir:
                fall_particles.draw()
            player.draw()
            screen.draw.text(
                f"Time Elapsed: {round(time / 1000, 2)}s",
                topleft=(50, 50),
                fontname="pixel_font",
                fontsize=23,
            )
            if phasing:
                screen.draw.text(
                    f"Phase Seconds: {phasing_seconds}s",
                    topright=(WIDTH - 50, 50),
                    fontname="pixel_font",
                    fontsize=46,
                )

        case "lost":
            screen.clear()
            screen.fill("black")
            screen.draw.text(
                "Game Over", center=(WIDTH // 2, HEIGHT // 2), fontsize=92, fontname="pixel_font", color="red"
            )

        case "Win!":
            screen.clear()
            screen.fill("darkgreen")
            screen.draw.text(
                "YOU WIN!", center=(WIDTH // 2, HEIGHT // 2), fontsize=92, fontname="pixel_font", color="green"
            )
            screen.draw.text(
                f"You beat it in {round(time / 1000, 2)} seconds!",
                center=(WIDTH // 2, HEIGHT // 2 + 100),
                fontsize=68,
                fontname="pixel_font",
                color="green",
            )
        case "win level":
            screen.clear()
            screen.fill("darkblue")
            screen.draw.line(
                start=(WIDTH // 2 - 600, HEIGHT // 2 - 130),
                end=(WIDTH // 2 + 600, HEIGHT // 2 - 130),
                width=10,
                color="white",
            )
            screen.draw.text(
                "Level Clear!",
                center=(WIDTH // 2, HEIGHT // 2 - 200),
                fontname="pixel_font",
                fontsize=124,
                color="white",
            )
            screen.draw.text(
                "To go to next level press:",
                center=(WIDTH // 2, HEIGHT // 2),
                fontname="pixel_font",
                fontsize=64,
                color="white",
            )
            if game.frame_count % 90 in range(0, 45):
                screen.draw.text(
                    "Enter",
                    center=(WIDTH // 2, HEIGHT // 2 + 100),
                    fontname="pixel_font",
                    fontsize=100,
                    color="white",
                )

        case "Pop Up":
            screen.clear()
            level.draw()
            player.draw()
            drawPopUpBox()


updateRunOnce = True


def update():
    global gravity, phase_ability, phasing, fastfall, camTranslation, updateRunOnce, time

    if game.state == "lost":
        music.pause()
        if updateRunOnce:
            sounds.game_over.play()
            updateRunOnce = False
        return
    if game.state == "Win!":
        music.pause()
        return
    if game.state == "Pop Up":
        return
    if game.state == "win level":
        music.pause()
        return
    updateRunOnce = True

    if foresighting:
        camTranslation += TILE_SIZE * SCALE * 4.5

    camTranslation *= 0.5
    player.y += camTranslation

    level.follow(player, wall_particles)

    player.y -= camTranslation

    player.velocity_y += gravity
    # Cap speed if not gotten fall ability
    if player.velocity_y >= 55 and fall_speed_ability is False:
        player.velocity_y = 55
    player.x += player.velocity_x
    player.y += player.velocity_y
    nonCollisionBasedAbilities()
    collisions()
    animations()

    fall_particles.bottom = player.bottom + 5
    fall_particles.x = player.x
    time += 16.66666667


music_toggle = True


def on_key_down(key):
    global \
        smash_ability, \
        fall_speed_ability, \
        phase_ability, \
        toggle_smash, \
        toggle_fall_speed_ctrl, \
        toggle_phasing, \
        line_index, \
        in_window, \
        maps_index, \
        phasing_seconds, \
        dash, \
        music_toggle

    if key == keys.RIGHT:
        level.rotate(90, around=player, others=wall_particles, duration=0.25)
    if key == keys.LEFT:
        level.rotate(-90, around=player, others=wall_particles, duration=0.25)
    if key == keys.SPACE:
        level.rotate(180, around=player, others=wall_particles, duration=0.25)

    if key == keys.RETURN:
        match game.state:
            case "Pop Up":
                line_index += 1
                if line_index == len(current_line):
                    in_window = False
                    game.state = "playing"
            case "win level":
                maps_index += 1
                game.restart()
    if key == keys.M:
        if music_toggle:
            music.pause()
            music_toggle = False
        else:
            music.unpause()
            music_toggle = True

    if key == keys.LSHIFT and phase_ability:
        if phasing_seconds == 0:
            phasing_seconds = 3

    # Dev Keys for if you get stuck:

    # if key == keys.KP_1:
    #     if fall_speed_ability:
    #         fall_speed_ability = False
    #     else:
    #         fall_speed_ability = True
    # if key == keys.KP_2:
    #     if smash_cords:
    #         smash_ability = False
    #     else:
    #         smash_ability = True
    # if key == keys.KP_3:
    #     if phase_ability:
    #         phase_ability = False
    #     else:
    #         phase_ability = True
    # if key == keys.KP_4:
    #     game.state = "win level"
    # if key == keys.KP_5:
    #     print(f"""Background: {len(background)}\n
    #             Walls: {len(walls)}\n
    #             Removeable Walls: {len(removeable_walls)}\n
    #             Doors: {len(doors)}\n
    #             Hazards: {len(hazards)}\n
    #             Winhole: {len(winhole)}""")


i = 0
runOnce = False


def collisions():
    global \
        inAir, \
        power_ups, \
        smash_ability, \
        phase_ability, \
        fall_speed_ability, \
        in_window, \
        line_index, \
        current_line, \
        key_gotten, \
        current_door_pos, \
        doors_index, \
        foresight_ability, \
        dash, \
        runOnce, \
        i

    # Walls
    collision_index_walls = player.collidelist(walls)

    def move_below():
        player.y = walls[collision_index_walls].bottom

    if collision_index_walls != -1:
        if (
            walls[collision_index_walls].tile_col == 14
            and walls[collision_index_walls].tile_row == 12
            or walls[collision_index_walls].tile_col == 15
            and walls[collision_index_walls].tile_row == 12
        ):
            dash = True
            if dash:
                if keyboard.DOWN:
                    sounds.teleport.play()
                    player.top = walls[collision_index_walls].bottom
                    dash = False
                else:
                    player.bottom = walls[collision_index_walls].top
                    player.velocity_y = 0
        else:
            player.bottom = walls[collision_index_walls].top
            player.velocity_y = 0

    # Removeable Walls + Smash Ability
    collision_index_removeablewalls = player.collidelist(removeable_walls)
    if collision_index_removeablewalls != -1:
        if smash_ability and player.velocity_y > 40 and fastfall:
            wall_particles.append(Actor(wall_particles_sprites, scale=7))
            wall_particles[-1].pos = removeable_walls[collision_index_removeablewalls].pos
            wall_particles[-1].isShowing = True
            removeable_walls.pop(collision_index_removeablewalls)
            sounds.smash.play()
            return
        player.bottom = removeable_walls[collision_index_removeablewalls].top
        player.velocity_y = 0

    # Hazards + Phase Ability
    collision_index_hazards = player.collidelist(hazards)
    if collision_index_hazards != -1 and phasing is False:
        game.lose(2)
    elif collision_index_hazards != -1:
        return

    # Doors
    collision_index_doors = player.collidelist(doors)
    if collision_index_doors != -1 and key_gotten is False:
        player.bottom = doors[collision_index_doors].top
        player.velocity_y = 0
    elif key_gotten:
        current_door_pos = doors_pos[maps_index]
        for doors_index in range(len(current_door_pos)):
            row, col = current_door_pos[doors_index]
            door = doors.get_tile(row, col)
            if door:
                door.set_tile_image(0, 0)

    # Power Ups
    player_map_pos = level.pos_to_map(player.x, player.y)
    collision_index_collectables = player.collidelist(collectables)
    if collision_index_collectables != -1:
        # Where abilities are located:
        # (11, 12) = falling control ; (13, 26) = phase ability ; (25, 49) = smash ability
        sounds.power_up.set_volume(0.2)
        sounds.power_up.play()
        if player_map_pos == fall_cords[maps_index]:
            collectables.pop(collision_index_collectables)
            fall_speed_ability = True
            current_line = pop_up_text["air control"]
            line_index = 0
            in_window = True
            game.state = "Pop Up"
        elif player_map_pos == phase_cords[maps_index]:
            collectables.pop(collision_index_collectables)
            phase_ability = True
            current_line = pop_up_text["phase"]
            line_index = 0
            in_window = True
            game.state = "Pop Up"
        elif player_map_pos == smash_cords[maps_index]:
            collectables.pop(collision_index_collectables)
            smash_ability = True
            current_line = pop_up_text["smash"]
            line_index = 0
            in_window = True
            game.state = "Pop Up"
        elif player_map_pos == key_cords[maps_index]:
            collectables.pop(collision_index_collectables)
            key_gotten = True
            current_line = pop_up_text["key"]
            line_index = 0
            in_window = True
            game.state = "Pop Up"
        elif player_map_pos == foresight_cords[maps_index]:
            collectables.pop(collision_index_collectables)
            foresight_ability = True
            current_line = pop_up_text["foresight"]
            line_index = 0
            in_window = True
            game.state = "Pop Up"
        else:
            return

    # Win Condition
    collision_index_winhole = player.collidelist(winhole)
    if collision_index_winhole != -1:
        game.state = "win level"

    # Falling Detection
    if collision_index_hazards == -1 and collision_index_walls == -1 and collision_index_removeablewalls == -1:
        inAir = True
        if runOnce is False:
            sounds.landing.stop()
            sounds.falling_sound.set_volume(0.2)
            sounds.falling_sound.play()
            runOnce = True
    else:
        inAir = False
        if runOnce:
            sounds.falling_sound.fadeout(350)
            sounds.landing.set_volume(0.2)
            sounds.landing.play()
            runOnce = False


def nonCollisionBasedAbilities():
    global phasing, gravity, fastfall, foresighting, WIDTH, HEIGHT, resize_index, phasing_seconds

    if phasing_seconds > 0:
        phasing = True
        if game.frame_count % 60 == 0:
            phasing_seconds -= 1
    else:
        phasing = False

    if inAir and fall_speed_ability:
        if keyboard.UP:
            gravity = 0.1
            fastfall = False
        elif keyboard.DOWN:
            gravity = 1
            fastfall = True
        else:
            gravity = 0.5
            fastfall = False

    if foresight_ability:
        resize_index = 0
        scaleFactor = 5 / 7
        resetScaleFactor = 7 / 5
        row, col = level.pos_to_map(player.x, player.y)
        if keyboard.LCTRL:
            foresighting = True
        else:
            foresighting = False


def drawPopUpBox():
    if in_window:
        screen.draw.filled_rect(pop_up_box, color="black")
        screen.draw.rect(pop_up_box, color="white", width=10)
        screen.draw.text(
            current_line[line_index],
            topleft=(pop_up_box.left + 20, pop_up_box.top + 20),
            width=pop_up_box.width - 40,
            color="white",
            fontname="pixel_font",
            fontsize=46,
        )
        screen.draw.text(
            "Press Enter",
            bottomright=(pop_up_box.right - 20, pop_up_box.bottom - 20),
            width=pop_up_box.width - 40,
            color="white",
            fontname="pixel_font",
            fontsize=24,
        )


falling_sprite = False


def animations():
    global falling_sprite, i
    if inAir and falling_sprite is False:
        player.sprite = player_sprites[0]
        falling_sprite = True
    elif inAir is False and falling_sprite:
        player.sprite = player_sprites[1]
        falling_sprite = False
        fall_particles_sprites.fps = 2

    if inAir:
        if game.frame_count % 20 == 0:
            fall_particles_sprites.fps += 1
            fall_particles.sprite = fall_particles_sprites
    else:
        fall_particles_sprites.fps = 2


def draw_list(list):
    if len(list) == 0:
        return
    else:
        for i in range(len(list)):
            list[i].draw()


pgzrun.go()
