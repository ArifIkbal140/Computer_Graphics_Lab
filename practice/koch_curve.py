import turtle

screen = turtle.Screen()
screen.setup(1300,800)
screen.title("Koch_curve Snowflak")
t = turtle.Turtle()
t.speed(10)
t.pensize(2)

def koch(length, depth):
    if(depth == 0):
        t.forward(length)
    else:
        koch(length/3, depth-1)
        t.left(60)
        koch(length/3, depth-1)
        t.right(120)
        koch(length/3, depth-1)
        t.left(60)
        koch(length/3, depth-1)

depth = 1
t.penup()
t.goto(-200,100)
t.pendown()

for i in range(3):

    koch(400, depth)
    t.right(120)

writer = turtle.Turtle()
writer.hideturtle()
writer.penup()
writer.goto(0,300)
writer.write(
    "Koch Snowflake"
    "\ndepth = "+str(depth),
    align = "center",
    font=("Arial", 20, "bold")
)



t.hideturtle()
turtle.done()