import math
import turtle
t = turtle.Turtle()
screen = turtle.Screen()
screen.setup(1000,700)
screen.title("2D transformation")
t.speed(4)
t.pensize(2)

# x axis
t.penup()
t.goto(-300,0)
t.pendown()
t.goto(300,0)
t.write("X", font = ("Arial", 12 , "bold"))

#y_axis

t.penup()
t.goto(0,-250)
t.pendown()
t.goto(0,250)
t.write("Y", font = ("Arial", 12 , "bold"))


# triangle
A = [(10,10),(100,10),(50,80)]

def draw(p,c,name):
    t.color(c)
    t.pensize(2)
    t.penup()
    t.goto(p[0])
    t.pendown()

    for point in p[1:]+[p[0]]:
        t.goto(point)

    t.penup()
    t.goto(p[0][0], p[0][1] - 20)
    t.write(name, font=("Arial", 10, "bold"))


draw(A,"black","original")

tx = 110
ty = 120
B = [(x+tx, y+ty) for  x,y in A]
draw(B,"Blue","translation")

sx = 2
sy = 2
S = [(x*sx,y*sy) for x,y in A]
draw(S,"red","scaling")

a = math.radians(180)
R=[(x*math.cos(a)-y*math.sin(a), x*math.sin(a)+y*math.cos(a)) for x,y in A]
draw(R,"green","rotaion")

t.hideturtle()
turtle.done()

