from pico2d import *
from math import *
open_canvas()

deg=0
x = 400
y = 90
grass = load_image('grass.png')
character = load_image('character.png')
while True:
    while (x<790):

        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        x=x+2
        delay(0.01)
    while (y<560):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        y = y + 2
        delay(0.01)
    while (x>10):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        x = x - 2
        delay(0.01)
    while (y > 90):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        y = y - 2
        delay(0.01)
    while (x < 400):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        x = x + 2
        delay(0.01)
    deg=0
    while(deg<361):
        clear_canvas_now()
        grass.draw_now(400, 30)

        theta = deg*pi/180
        x = 400 - 270 * sin(theta)
        y = 360 - 270 * cos(theta)

        character.draw_now(x, y)
        deg=deg+2
        delay(0.01)



