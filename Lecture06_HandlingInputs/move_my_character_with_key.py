from pico2d import *

open_canvas()
grass = load_image('TUK_GROUND.png')
character = load_image('animation_sheet.png')

running = True
x = 800 // 2
y = 90
dirX = 0
dirY = 0
frame = 0

height_y = 200
def handle_events():
    global running, dirX,height_y,dirY
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_RIGHT: # 오른쪽
                height_y = 300
                dirX = 1
            elif event.key == SDLK_LEFT: #왼쪽
                height_y = 200
                dirX = -1
            elif event.key == SDLK_UP: # 위
                dirY = 1
            elif event.key == SDLK_DOWN:  #  아래
                dirY = -1
            elif event.key == SDLK_ESCAPE:
                running = False
        elif event.type == SDL_KEYUP:
            if event.key == SDLK_RIGHT and dirX == 1:
                dirX = 0
            elif event.key == SDLK_LEFT and dirX == -1:
                dirX = 0
            elif event.key == SDLK_UP and dirY == 1:
                dirY = 0
            elif event.key == SDLK_DOWN and dirY == -1:
                dirY = 0

while running:
    clear_canvas()
    grass.draw(400, 500)

    character.clip_draw(frame * 100, height_y, 100, 100, x, y)
    update_canvas()
    handle_events()
    frame = (frame + 1) % 8
    x += dirX * 5
    y += dirY * 5
    if x > 780:
        x = 780
    elif x < 10:
        x = 10
    if y > 570:
        y = 570
    elif y < 30:
        y = 30
    delay(0.05)
#끝!!
close_canvas()