import colorgram
#colors = colorgram.extract('hirstpainting.jpg', 30)

#rgb = []
#for color in colors:
#    r = color.rgb.r
#    g = color.rgb.g
#    b = color.rgb.b
#    new_color = (r, g, b)
#    rgb.append(new_color)

#print(rgb)
import turtle
import random
color_list = [ (144, 76, 50), (188, 165, 117), (248, 244, 246), (166, 153, 36), (14, 46, 85), (139, 185, 176), (146, 56, 81), (42, 110, 136), (59, 120, 99), (145, 170, 177), (87, 35, 30), (64, 152, 169), (220, 209, 93), (110, 37, 31), (100, 145, 111), (165, 99, 131), (91, 122, 172), (158, 138, 158), (177, 104, 82), (55, 52, 85), (206, 182, 195), (68, 48, 63), (73, 51, 71), (173, 201, 194), (175, 198, 201), (213, 182, 176), (37, 47, 45)]

turtle.colormode(255)

def draw_dot():
    random_color = random.choice(color_list)
    r = random_color[0]
    g = random_color[1]
    b = random_color[2]
    turtle.pencolor(r, g, b)
    turtle.dot(20)


def draw_row():
    for i in range(1, 11):
        draw_dot()
        turtle.penup()
        turtle.forward(50)
        turtle.pendown()

y = -250
turtle.penup()
turtle.setposition(-250, y)

for i in range(1, 11):
    draw_row()
    turtle.penup()
    y += 50
    turtle.setposition(-250, y)

turtle.exitonclick()