import pygame
import random
# pygame initialization
pygame.init()
clock = pygame.time.Clock()

WIDTH = 800
HEIGHT = 400

window = pygame.display.set_mode((WIDTH,HEIGHT))

# prepare messages
pygame.font.init()
font = pygame.font.SysFont('Comic Sans', 24)
help0 = font.render("Type esc to quit.", True, (0,0,0))
help1 = font.render("Use the left and right arrows to move side to side.", True, (0, 0, 0))
help2 = font.render("Use the up and down arrows to move up and down.", True, (0,0,0))
help3 = font.render("Press h to toggle help.", True, (0, 0, 0))

# set window title
pygame.display.set_caption("Walker")
pygame.display.update()

#background prep
bg= pygame.image.load("images/bg2.jpg")
bg_help = pygame.image.load("images/bg4.jpg")


IMAGE_WIDTH = 192
IMAGE_HEIGHT = 256
NUM_FRAMES = 8

character_images = {
    "left_idle": pygame.image.load("images/femaleAdventurer_left_idle.png"),
    "left_walk0": pygame.image.load("images/femaleAdventurer_left_walk0.png"),
    "left_walk1": pygame.image.load("images/femaleAdventurer_left_walk1.png"),
    "left_walk2": pygame.image.load("images/femaleAdventurer_left_walk2.png"),
    "left_walk3": pygame.image.load("images/femaleAdventurer_left_walk3.png"),
    "left_walk4": pygame.image.load("images/femaleAdventurer_left_walk4.png"),
    "left_walk5": pygame.image.load("images/femaleAdventurer_left_walk5.png"),
    "left_walk6": pygame.image.load("images/femaleAdventurer_left_walk6.png"),
    "left_walk7": pygame.image.load("images/femaleAdventurer_left_walk7.png"),
    "right_idle": pygame.image.load("images/femaleAdventurer_right_idle.png"),
    "right_walk0": pygame.image.load("images/femaleAdventurer_right_walk0.png"),
    "right_walk1": pygame.image.load("images/femaleAdventurer_right_walk1.png"),
    "right_walk2": pygame.image.load("images/femaleAdventurer_right_walk2.png"),
    "right_walk3": pygame.image.load("images/femaleAdventurer_right_walk3.png"),
    "right_walk4": pygame.image.load("images/femaleAdventurer_right_walk4.png"),
    "right_walk5": pygame.image.load("images/femaleAdventurer_right_walk5.png"),
    "right_walk6": pygame.image.load("images/femaleAdventurer_right_walk6.png"),
    "right_walk7": pygame.image.load("images/femaleAdventurer_right_walk7.png")
}

data = {
        "x":0,
        "y": HEIGHT - IMAGE_HEIGHT,
        "x_speed":0,
        "y_speed":0,
        "facing": "right",
        "frame":0,
        "mode": "game",
        "score":0,
        "object_x":0,
        "object_y": -120,
        "object_yspeed": 10,
        "object_type": "coin",
        "character_bb": (40,76,112,180),
        "coin_bb": (32, 32, 64, 64),
        "bomb_bb": (11, 12, 104, 115)}
bomb_image = pygame.image.load("images/Dropped Image.png")
coin_image = pygame.image.load("images/Dropped Image (2).png")
#coin_image = pygame.transform.scale(window, (30,30))
object_types = ["bomb", "coin"]
def collision():
    cbx, cby, cbw, cbh = data["character_bb"]
    cl = data["x"] + cbx
    cr = data["x"] + cbx +cbw
    ct = data["y"] + cby
    cb = data["y"] + cby + cbh

    type = data["object_type"]
    obx, oby, obw, obh = data[type + "_bb"]
    ol = data["object_x"] + obx
    o_r = data["object_x"] + obx + obw
    ot = data["object_y"] + oby
    ob = data["object_y"] +oby + obh
    return cr >= ol and cl <= o_r and cb >= ot and ct <= ob


def update_character():
    keys = pygame.key.get_pressed()
    if keys[pygame.K_RIGHT] and keys[pygame.K_LEFT]:
        data["x_speed"] = 0
    elif keys[pygame.K_RIGHT]:
        data["x_speed"] = 10
        data["facing"] = "right"
    elif keys[pygame.K_LEFT]:
        data["x_speed"] = -10
        data["facing"] = "left"
    else:
        data["x_speeds"] = 0
    new_x = data["x"] + data["x_speed"]
    if new_x >= WIDTH - IMAGE_WIDTH:
        new_x = WIDTH - IMAGE_WIDTH
        data["x_speed"] = 0
    elif new_x <= 0:
        new_x = 0
        data["x_speed"] = 0
    data["x"] = new_x

    if collision():
        if data["object_type"] == "coin":
            data["score"] += 1
            reset_object()
            print(data["score"])
        else:
            print("GAME OVER!")
            data["mode"] = "game_over"

def draw_character():
    direction = data["facing"]
    speed = data["x_speed"]
    image_name = ""
    image = character_images["right_idle"]
    x = data["x"]
    y = data["y"]
    if speed != 0:
        new_frame = data["frame"] +1
        if new_frame >= NUM_FRAMES:
            new_frame = 0
        data["frame"] = new_frame
        image_name = direction + "_walk" + str(new_frame)
    else:
        image_name = direction + "_idle"
    image = character_images[image_name]
    window.blit(image, (x,y))

def jump():
    keys = pygame.key.get_pressed()
    new_y = data["y"]
    if keys[pygame.K_UP]:
        data["y_speed"] = -5
        new_y += data["y_speed"]
        #if new_y <= HEIGHT - IMAGE_HEIGHT:
            #new_y = HEIGHT - IMAGE_HEIGHT
            #data["y_speed"] = 0
    elif keys[pygame.K_DOWN]:
        data["y_speed"] = 5
        new_y += data["y_speed"]
        if new_y >= HEIGHT - IMAGE_HEIGHT:
            new_y = HEIGHT - IMAGE_HEIGHT
        elif new_y <= HEIGHT +IMAGE_HEIGHT:
            new_y = HEIGHT + IMAGE_HEIGHT
    data["y"] = new_y

def draw_background():
    window.blit(bg, (0,0))

def draw_object():
    x = data["object_x"]
    y= data["object_y"]
    type = data["object_type"]
    if type == "coin":
        window.blit(coin_image, (x,y,))
    else:
        window.blit(bomb_image, (x,y,))

def reset_object():
    data["object_y"] = -128
    data["object_x"] = random.randint(0, WIDTH - IMAGE_WIDTH)
    data["object_type"] = random.choice(object_types)

def update_object():
    new_y = data["object_y"] + data["object_yspeed"]
    if new_y >= HEIGHT:
        reset_object()
    else:
        data["object_y"] = new_y

def draw_score():
    font = pygame.font.SysFont("Comic Sans", 20)
    score = font.render("Score: " + str(data["score"]), True, (0,0,0))
    window.blit(score, (0,0))

def draw_gameover():
    font1 = pygame.font.SysFont("Ariel Black", 100)
    font2 = pygame.font.SysFont("Ariel Black", 50)
    text1 = "GAME OVER!"
    text2 = "Your score was " + str(data["score"])
    gameover = font1.render(text1, True, (random.randint(0,255), 30, 130))
    score_text = font2.render(text2, True, (random.randint(0,255), random.randint(0,255), random.randint(0,255)))
    window.blit(gameover, (180, 100))
    window.blit(score_text, (260, 170))

def draw_help():
    bg = pygame.transform.scale(bg_help, (WIDTH, HEIGHT))
    window.blit(bg, (0,0))
    window.blit(help0, (0,0))
    window.blit(help1, (0,30))
    window.blit(help2, (0,60))
    window.blit(help3, (0,90))

def redraw():
    if data["mode"] == "game":
        update_object()
        jump()
        update_character()
        draw_background()
        draw_character()
        draw_object()
        draw_score()
    elif data["mode"] == "help":
        draw_help()
    else:
        draw_gameover()
    pygame.display.update()

def run_app():
    app_is_running = True
    while app_is_running==True:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    app_is_running = False
                elif event.key == pygame.K_r:
                    if data["mode"] == "game_over":
                        data["mode"] = "game"
                        data["score"] = 0
                        reset_object()
                elif event.key == pygame.K_h:
                    if data["mode"] == "game":
                        data["mode"] = "help"
                        data["score"] = 0
                    elif data["mode"] == "help":
                        data["mode"] = "game"
            elif event.type == pygame.QUIT:
                app_is_running = False

        redraw()
        clock.tick(24)
    pygame.quit()

run_app()
