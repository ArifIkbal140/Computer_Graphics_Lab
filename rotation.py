import turtle, math
screen = turtle.Screen()
screen.setup(1000, 700)
t = turtle.Turtle()
t.speed(4)
t.pensize(2)

# X-Y Axis
t.penup(); t.goto(-300, 0); t.pendown(); t.goto(300, 0); t.write(" X", font=("Arial", 12, "bold"))
t.penup(); t.goto(0, -250); t.pendown(); t.goto(0, 250); t.write(" Y", font=("Arial", 12, "bold"))

# Original triangle
A = [(50,30), (200,30), (125,150)]

def draw(P, c):
    t.color(c)
    t.pensize(3)
    t.penup()
    t.goto(P[0])
    t.pendown()

    for p in P[1:] + [P[0]]:
        t.goto(p)

# Draw original
draw(A, "black")

# Rotation angle
a = math.radians(45)

# Rotated points
B = [
    (x*math.cos(a) - y*math.sin(a),
     x*math.sin(a) + y*math.cos(a))
    for x, y in A
]

# Draw rotated triangle
draw(B, "red")

t.hideturtle()
turtle.done()