import pygame
import time
import pygame_widgets
from pygame_widgets.button import Button
import pyperclip
import arrows

pygame.init()

screen = pygame.display.set_mode((500,500))

res = [[0 for _ in range(16)] + [1,0] for _ in range(16)]

# def copy_res():
#     res_text="/rom 16 18 "
#     for i in res:
#         res_text += "0b01" + "".join(map(str, i))[::-1] + " "
#     print(res_text)
#     pyperclip.copy(res_text)

def rom(data):
    m = arrows.Map()

    y = 0
    for num in data:
        x = 0
        for id in range(0, len(num), 2):
            bit1 = num[id]
            bit2 = num[id+1]
            if bit1 == 0 and bit2 == 0:
                m.get(x, y).type = arrows.ArrowType.Arrow
            elif bit1 == 1 and bit2 == 1:
                m.get(x, y).type = arrows.ArrowType.SplitterUpRightLeft
            elif bit1 == 1 and bit2 == 0:
                m.get(x, y).type = arrows.ArrowType.SplitterUpRight
            elif bit1 == 0 and bit2 == 1:
                m.get(x, y).type = arrows.ArrowType.SplitterUpRight
                m.get(x, y).flipped = True
            m.get(x, y).direction = arrows.Direction.East
            m.get(x, y + 1).type = arrows.ArrowType.BlueArrow
            m.get(x, y + 1).direction = arrows.Direction.South
            x += 1
        m.get(-1, y).direction = arrows.Direction.East
        y += 2

    return m.export()

def copy_res():
    pyperclip.copy(rom([[x for sublist in res[::-1] for x in sublist]]))


copyBtn = Button(screen, 330, 10, 100, 50, text="copy", onClick=copy_res, pressedColour=(0,200,0))

drowing = False
ersing = False

run = True
while run:
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                drowing = True
            if event.button == 3:
                ersing = True
        if event.type == pygame.MOUSEBUTTONUP:
            drowing = False
            ersing = False
    mx, my = pygame.mouse.get_pos()

    try:
        if drowing: res[my//20][mx//20] = 1
        if ersing: res[my//20][mx//20] = 0
    except: pass

    screen.fill((250,250,250))

    for y in range(16):
        for x in range(16):
            if res[y][x] == 1:
                pygame.draw.rect(screen, (250, 0, 0), (x * 20, y * 20, 20, 20))
            pygame.draw.rect(screen, (200,200,200), (x*20, y*20, 20, 20), 1)
    pygame.draw.line(screen, (0,0,0), (160, 0), (160, 320), 2)
    pygame.draw.line(screen, (0,0,0), (0, 160), (320, 160), 2)

    pygame_widgets.update(events)


    pygame.display.flip()
    time.sleep(0.01)
