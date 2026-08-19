import math
import turtle



screen = turtle.Screen()
screen.setup(1000, 700)

t = turtle.Turtle()
t.speed(0)
t.pensize(2)
# Same y for bottom two points
A = [(50,30), (200,30), (125,150)]

# X-Y axis
t.pensize(1)

t.penup()
t.goto(-300,0)
t.pendown()
t.goto(300,0)
t.write(" X", font=("Arial", 12, "bold"))

t.penup()
t.goto(0,-250)
t.pendown()
t.goto(0,250)
t.write(" Y", font=("Arial", 12, "bold"))


def draw(P, c):
    t.color(c)
    t.pensize(2)

    t.penup()
    t.goto(P[0])
    t.pendown()

    for p in P[1:] + [P[0]]:
        t.goto(p)

    # Vertices
    for p in P:
        t.penup()
        t.goto(p)
        t.dot(7, c)


# Original
draw(A, "black")

# Translation
tx, ty = 150, 100
sx, sy = 2,2
a = math.radians(45)

B = [(x + tx, y + ty) for x, y in A]
C = [(x*sx, y*sy) for x, y in A]
D = [
    (x*math.cos(a) - y*math.sin(a),
     x*math.sin(a) + y*math.cos(a))
    for x, y in A
]

# Translated
draw(B, "blue")
draw(C,"green")
draw(D,"red")

t.hideturtle()
turtle.done()