import math
import turtle
screen = turtle.Screen()
screen.setup(1000,700)
screen.title("anything")

t = turtle.Turtle()
t.pensize(2)
t.speed(4)
t.pencolor("violet")

t.penup()
t.goto(-300,0)
t.pendown()
t.goto(300,0)
t.write("X",font = ("Arial", 12, "bold"))

t.penup()
t.goto(0,-250)
t.pendown()
t.goto(0,250)
t.write("Y",font = ("Arial", 12, "bold"),)

screen.tracer(2)

def dda(x1,y1,x2,y2):

    dx = x2-x1
    dy = y2-y1
    steps = max(abs(dx),abs(dy))
    x_inc = dx/steps
    y_inc = dy/steps

    x = x1
    y = y1

    # t.penup()
    # t.goto(x,y)
    # t.dot(3,"blue")
    # t.pendown()

    for i in range(steps+1):
        t.penup()
        t.pensize(2)
        t.goto(round(x),round(y))
        t.dot(3,"red")
        t.pendown()

        x = x+x_inc
        y = y+y_inc

    t.penup()
    t.goto(x1-10,y1+5)
    t.write("A(" + str(x1) + "," + str(y1) + ")", font=("Arial",12,"bold"))

    t.penup()
    t.goto(x2+5,y2+5)
    t.write("B(" + str(x2) + "," + str(y2) + ")", font=("Arial",12,"bold"))

dda(-200,-200,200,150)


writer = turtle.Turtle()
writer.penup()
writer.goto(0,280)
writer.hideturtle()
writer.write(
    "DDA",
    align="center",
    font = ("Arial", 20, "bold")

)

t.hideturtle()
turtle.done()

        