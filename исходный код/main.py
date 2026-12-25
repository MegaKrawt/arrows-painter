import pygame
import time
import pygame_widgets
from pygame_widgets.button import Button
from pygame_widgets.toggle import Toggle
import pyperclip
import arrows

pygame.init()

screen = pygame.display.set_mode((550,500))

res = [[0 for _ in range(16)] for _ in range(16)]
res_cl = [[1 for _ in range(16)] for _ in range(16)]

# def copy_res():
#     res_text="/rom 16 18 "
#     for i in res:
#         res_text += "0b01" + "".join(map(str, i))[::-1] + " "
#     print(res_text)
#     pyperclip.copy(res_text)

def rom(data, data_clear):
    m = arrows.Map()

    y = len(data) * 2 - 1
    for num in data:
        x = len(num) // 2 - 1
        for id in range(0, len(num), 2):
            bit1 = num[id]
            bit2 = num[id + 1]
            if bit1 == 0 and bit2 == 0:
                m.get(x, y).type = arrows.ArrowType.Arrow
            elif bit1 == 1 and bit2 == 1:
                m.get(x, y).type = arrows.ArrowType.SplitterUpRightLeft
            elif bit1 == 1 and bit2 == 0:
                m.get(x, y).type = arrows.ArrowType.SplitterUpRight
            elif bit1 == 0 and bit2 == 1:
                m.get(x, y).type = arrows.ArrowType.SplitterUpRight
                m.get(x, y).flipped = True
            m.get(x, y).direction = arrows.Direction.West
            m.get(x, y - 1).type = arrows.ArrowType.BlueArrow
            m.get(x, y - 1).direction = arrows.Direction.North
            x -= 1
        m.get(len(num) // 2, y).direction = arrows.Direction.West
        y -= 2

        y = len(data_clear) * 2 - 1
        for num in data_clear:
            x = -len(num) // 2 - 2
            for id in range(0, len(num), 2):
                bit1 = num[id]
                bit2 = num[id + 1]
                if bit1 == 0 and bit2 == 0:
                    m.get(x, y).type = arrows.ArrowType.Arrow
                elif bit1 == 1 and bit2 == 1:
                    m.get(x, y).type = arrows.ArrowType.SplitterUpRightLeft
                elif bit1 == 0 and bit2 == 1:
                    m.get(x, y).type = arrows.ArrowType.SplitterUpRight
                elif bit1 == 1 and bit2 == 0:
                    m.get(x, y).type = arrows.ArrowType.SplitterUpRight
                    m.get(x, y).flipped = True
                m.get(x, y).direction = arrows.Direction.East
                m.get(x, y - 1).type = arrows.ArrowType.BlueArrow
                m.get(x, y - 1).direction = arrows.Direction.North
                x += 1
            m.get(-2, y).direction = arrows.Direction.East
            y -= 2


    return m.export()

def copy_res():
    pyperclip.copy(rom([[x for sublist in res[::-1] for x in sublist]],
                       [[x for sublist in res_cl[::-1] for x in sublist]]))

def rotate_90_cw():
    global res, res_cl
    matrix = res
    res = [list(row) for row in zip(*reversed(matrix))]
    matrix = res_cl
    res_cl = [list(row) for row in zip(*reversed(matrix))]

def flip_horizontal():
    global res, res_cl
    matrix = res
    res = [row[::-1] for row in matrix]
    matrix = res_cl
    res_cl = [row[::-1] for row in matrix]

def flip_vertical():
    global res, res_cl
    res = res[::-1]
    res_cl = res_cl[::-1]



font30 = pygame.font.Font(None, 27)

copyBtn = Button(screen, 330, 10, 100, 50, text="copy", onClick=copy_res, pressedColour=(0,200,0))
cl_mod_toggle = Toggle(screen, 335, 70, 30, 20)
rotateBtn = Button(screen, 330, 100, 100, 50, text="rotate", onClick=rotate_90_cw, pressedColour=(0,200,0))
flip_horizontalBtn = Button(screen, 330, 160, 120, 50, text="flip_horizontal", onClick=flip_horizontal, pressedColour=(0,200,0))
flip_verticalBtn = Button(screen, 330, 220, 120, 50, text="flip_vertical", onClick=flip_vertical, pressedColour=(0,200,0))


drowing = False
ersing = False
cl_mod_toggle.getValue()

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

    if mx < 20*16 and my < 20*16:
        if cl_mod_toggle.getValue():
            if drowing: res_cl[my//20][mx//20] = 0
            if ersing: res_cl[my//20][mx//20] = 1
        else:
            if drowing: res[my//20][mx//20] = 1
            if ersing: res[my//20][mx//20] = 0


    screen.fill((250,250,250))

    for y in range(16):
        for x in range(16):
            if res_cl[y][x] == 0:
                pygame.draw.rect(screen, (0, 200, 200), (x * 20, y * 20, 20, 20))

    for y in range(16):
        for x in range(16):
            if res[y][x] == 1:
                pygame.draw.rect(screen, (250, 0, 0), (x * 20, y * 20, 20, 20))
            pygame.draw.rect(screen, (200,200,200), (x*20, y*20, 20, 20), 1)
    pygame.draw.line(screen, (0,0,0), (160, 0), (160, 320), 2)
    pygame.draw.line(screen, (0,0,0), (0, 160), (320, 160), 2)

    pygame_widgets.update(events)
    screen.blit(font30.render("прозрачная кисть", 1, (0,0,0)), (380, 70))

    pygame.display.flip()
    time.sleep(0.01)
