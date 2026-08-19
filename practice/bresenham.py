import turtle

screen = turtle.Screen()
screen.setup(1000, 700)
screen.title("Bresenham")
t = turtle.Turtle()
t.speed(3)
t.pensize(2)

# X-Y axis
t.penup(); t.goto(-300,0); t.pendown(); t.goto(300,0); t.write(" X", font=("Arial", 12, "bold"))
t.penup(); t.goto(0,-250); t.pendown(); t.goto(0,250); t.write(" Y", font=("Arial", 12, "bold"))

screen.tracer(2)
def bresenham(x1, y1, x2, y2):

    t.penup()
    t.goto(x1-10, y1+5)
    t.write("A",font=("Arial", 12, "bold"))

    dx = x2-x1
    dy = y2-y1

    p = 2*dy - dx

    x = x1
    y = y1

    t.penup()
    t.pensize(3)
    t.goto(x,y)
    t.dot(3,"red")
    

    while(x<x2):
        x = x+1
        if(p<0):
            p = p+ 2*dy
        else:
            y = y+1
            p = p+2*dy - 2*dx
        t.penup()
        t.pensize(3)
        t.goto(x,y)
        t.dot(2,"red")
        t.hideturtle()

    t.penup()
    t.goto(x2+5, y2+5)
    t.write("B", font=("Arial",12, "bold"))
    screen.update()


writer = turtle.Turtle()
writer.hideturtle()
writer.penup()
# Title
writer.goto(0, 300)
writer.write(
    "Bresenham",
    align="center",
    font=("Arial", 20, "bold")
)
bresenham(-200, -200, 200, 120)
turtle.done()
