
import turtle

t = turtle.Turtle()
t.speed(4)

# Clipping window
xmin, xmax = 100, 300
ymin, ymax = 50, 200

LEFT, RIGHT, BOTTOM, TOP = 1, 2, 4, 8

# Draw line
def line(x1, y1, x2, y2, color="black"):
    t.penup()
    t.goto(x1, y1)
    t.pendown()
    t.pencolor(color)
    t.goto(x2, y2)

# Region code
def code(x, y):
    c = 0

    if x < xmin: c |= LEFT
    if x > xmax: c |= RIGHT
    if y < ymin: c |= BOTTOM
    if y > ymax: c |= TOP

    return c

# Cohen-Sutherland clipping
def clip(x1, y1, x2, y2):

    c1 = code(x1, y1)
    c2 = code(x2, y2)

    while True:

        # Completely inside
        if not (c1 | c2):
            line(x1, y1, x2, y2, "green")
            break

        # Completely outside
        if c1 & c2:
            break

        #c = c1 if c1 else c2
        if c1 != 0:
            c = c1
        else:
            c = c2



        if c & TOP:
            y = ymax
            x = x1 + (x2-x1)*(y-y1)/(y2-y1)

        elif c & BOTTOM:
            y = ymin
            x = x1 + (x2-x1)*(y-y1)/(y2-y1)

        elif c & RIGHT:
            x = xmax
            y = y1 + (y2-y1)*(x-x1)/(x2-x1)

        else:
            x = xmin
            y = y1 + (y2-y1)*(x-x1)/(x2-x1)

        #Replace old endpoint
        if c == c1:
            x1, y1 = x, y
            c1 = code(x1, y1)
        else:
            x2, y2 = x, y
            c2 = code(x2, y2)


# X-Y Axis
line(-400, 0, 400, 0)
line(0, -300, 0, 300)

# Clipping rectangle
line(xmin, ymin, xmax, ymin, "blue")
line(xmax, ymin, xmax, ymax, "blue")
line(xmax, ymax, xmin, ymax, "blue")
line(xmin, ymax, xmin, ymin, "blue")

# Original line
x1, y1 = 180, 30
x2, y2 = 300, 300

line(x1, y1, x2, y2, "red")

# Clipped line
clip(x1, y1, x2, y2)

t.hideturtle()
turtle.done()