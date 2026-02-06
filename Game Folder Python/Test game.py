import pyglet
import random

window = pyglet.window.Window(1280,720,"SOM SOM GAME")

score_label = pyglet.text.Label(
    text="Score : ",
    font_name="Comic Sans MS",
    font_size=30,
    x=640, y=75,
    anchor_x="center",
    anchor_y="bottom",
    color=(255, 255, 255, 255)
)

key_label = pyglet.text.Label(
    text="Press R to Reset",
    font_name="Comic Sans MS",
    font_size=20,
    x=30, y=20,
    anchor_x="left",
    anchor_y="bottom",
    color=(255, 255, 255, 255)
)

start_label = pyglet.text.Label(
    text="Press E to Start",
    font_name="Comic Sans MS",
    font_size=50,
    x=640, y=200,
    anchor_x="center",
    anchor_y="center",
    color=(255, 255, 255, 255)
)

start_text = True

music = pyglet.media.load("Royalty Free Music.mp3", streaming=True)

player = pyglet.media.Player()
player.queue(music)
player.loop = True
player.play()
player.volume = 0.25

n_coin = pyglet.image.load("13.png")
ncoin_image = pyglet.sprite.Sprite(n_coin)
ncoin_image.scale = 0.25

b_coin = pyglet.image.load("17.png")
bcoin_image = pyglet.sprite.Sprite(b_coin)
bcoin_image.scale = 0.25

r_coin = pyglet.image.load("19.png")
rcoin_image = pyglet.sprite.Sprite(r_coin)
rcoin_image.scale = 0.25

bread = pyglet.image.load("5.png")
bread_image = pyglet.sprite.Sprite(bread)
bread_image.scale = 0.25

sad = pyglet.image.load("9.png")
sad_image = pyglet.sprite.Sprite(sad)
sad_image.scale = 0.25

main_char = pyglet.image.load_animation("main_char.gif")
mainchar_image = pyglet.sprite.Sprite(main_char)
mainchar_image.scale = 0.15
mainchar_image.x = -20
mainchar_image.y = 200

keys = pyglet.window.key.KeyStateHandler()
window.push_handlers(keys)

sky = pyglet.image.load("Sky.png")
sky_image1 = pyglet.sprite.Sprite(sky)
sky_image2 = pyglet.sprite.Sprite(sky)

sky_image1.x = 0
sky_image1.y = 0
sky_image2.x = sky.width
sky_image2.y = 0

speed = 350
bg_speed = 100
coin_speed = 150
bread_speed = 125

num_ncoins = 15
ncoins = []
rcoins = []
bcoins = []
breads = []
sads = []

def check_collision(col1, col2):
    return (col1.x < col2.x + (col2.width-100) and
            col1.x + (col1.width-100) > col2.x and
            col1.y < col2.y + (col2.height-100) and
            col1.y + (col1.height-100) > col2.y)

score = 0

def reset_game():
    global score, ncoins, rcoins, bcoins, breads, sads, start_text
    score = 0

    mainchar_image.x = -20
    mainchar_image.y = 200

    ncoins.clear()
    rcoins.clear()
    bcoins.clear()
    breads.clear()
    sads.clear()

    for i in range(num_ncoins):
        x = random.randint(window.width, window.width*2)
        y = random.randint(200, window.height-200)
        if random.randint(1,20) == 5:
            ncoin_spawn = pyglet.sprite.Sprite(ncoin_image.image)
            ncoin_spawn.x = x + random.randint(-30,30)
            ncoin_spawn.y = y + random.randint(-30,30)
            ncoin_spawn.scale = 0.25
            ncoins.append(ncoin_spawn)
            
        if random.randint(1,3) == 1:
            bcoin_spawn = pyglet.sprite.Sprite(bcoin_image.image)
            bcoin_spawn.x = x + random.randint(-30,30)
            bcoin_spawn.y = y + random.randint(-30,30)
            bcoin_spawn.scale = 0.25
            bcoins.append(bcoin_spawn)

        if random.randint(1,5) == 4:
            rcoin_spawn = pyglet.sprite.Sprite(rcoin_image.image)
            rcoin_spawn.x = x + random.randint(-30,30)
            rcoin_spawn.y = y + random.randint(-30,30)
            rcoin_spawn.scale = 0.25
            rcoins.append(rcoin_spawn)
            
        if random.randint(1,6) == 6:
            sad_spawn = pyglet.sprite.Sprite(sad_image.image)
            sad_spawn.x = x + random.randint(-30,30)
            sad_spawn.y = y + random.randint(-30,30)
            sad_spawn.scale = 0.25
            sads.append(sad_spawn)

        if random.randint(1,8) == 8:
            bread_spawn = pyglet.sprite.Sprite(bread_image.image)
            bread_spawn.x = x + random.randint(-30,30)
            bread_spawn.y = y + random.randint(-30,30)
            bread_spawn.scale = 0.25
            breads.append(bread_spawn)

    sky_image1.x = 0
    sky_image2.x = sky.width

    start_text = False

    score_label.text = f"Score:{score}"

def check_bread_collision():
    for bread in breads:
        if check_collision(mainchar_image, bread):
            reset_game()
            break
    
def movement(dt):
    global score
    if keys[pyglet.window.key.R] and not start_text:
        reset_game()
    if keys[pyglet.window.key.E] and start_text:
        reset_game()
    
    if keys[pyglet.window.key.W]:
        mainchar_image.y += speed * dt
    if keys[pyglet.window.key.S]:
        mainchar_image.y -= speed * dt
    if keys[pyglet.window.key.A]:
        mainchar_image.x -= speed * dt
    if keys[pyglet.window.key.D]:
        mainchar_image.x += speed * dt

    if mainchar_image.x < -100:
        mainchar_image.x = -100
    if mainchar_image.y < -100:
        mainchar_image.y = -100
    if mainchar_image.x + mainchar_image.width > window.width + 100:
        mainchar_image.x = window.width - mainchar_image.width + 100
    if mainchar_image.y + mainchar_image.height > window.height + 100:
        mainchar_image.y = window.height - mainchar_image.height + 100

    sky_image1.x -= bg_speed * dt
    sky_image2.x -= bg_speed * dt

    if sky_image1.x + sky.width < 0:
        sky_image1.x = sky_image2.x + sky.width
    if sky_image2.x + sky.width < 0:
        sky_image2.x = sky_image1.x + sky.width

    for ncoin_spawn in ncoins + rcoins + bcoins + sads:
        ncoin_spawn.x -= coin_speed * dt
        if ncoin_spawn.x + ncoin_spawn.width < 0:
            ncoin_spawn.x = window.width + random.randint(0, 200)
            ncoin_spawn.y = random.randint(50, window.height-100)

    for coin_list, coin_type in [(ncoins,'n'),(rcoins,'r'),(bcoins,'b'),(sads,'s')]:
        for coin in coin_list:
            coin.x -= coin_speed * dt
            if coin.x + coin.width < 0:
                coin.x = window.width + random.randint(0, 200)
                coin.y = random.randint(50, window.height-100)
                
            if check_collision(mainchar_image, coin):
                coin.x = window.width + random.randint(0, 200)
                coin.y = random.randint(50, window.height-100)
                if coin_type == 'n':
                    score += 1
                elif coin_type == 'r':
                    score += 10
                elif coin_type == 'b':
                    score += 5
                elif coin_type == 's'and score > 25:
                    score -= 25
                    
                score_label.text = (f"Score:{score}")
                
    for bread in breads:
        bread.x -= bread_speed * dt
        if bread.x + bread.width < 0:
            bread.x = window.width + random.randint(0, 200)
            bread.y = random.randint(50, window.height-100)
                
    check_bread_collision()

pyglet.clock.schedule_interval(movement, 1/60) # 60 pps not fps
    
@window.event
def on_draw():
    window.clear()
    sky_image1.draw()
    sky_image2.draw()
    for ncoin_spawn in ncoins + rcoins + bcoins + breads + sads:
        ncoin_spawn.draw()
    mainchar_image.draw()
    score_label.draw()
    key_label.draw()
    if start_text:
        start_label.draw()

@window.event
def on_close():
    player.pause()
    player.delete()
    window.close()

pyglet.app.run()
