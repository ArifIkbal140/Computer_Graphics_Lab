import turtle

# =========================
# Screen Setup
# =========================
screen = turtle.Screen()
screen.setup(1000, 700)
t = turtle.Turtle()
t.speed(0)
t.pensize(1)
screen.bgcolor("white")
screen.title("DDA")


# =========================
# Draw X-Y Axis
# =========================

# X-axis
t.penup()
t.goto(-300, 0)
t.pendown()
t.goto(300, 0)
t.write(" X", font=("Arial", 12, "bold"))

# Y-axis
t.penup()
t.goto(0, -250)
t.pendown()
t.goto(0, 250)
t.write(" Y", font=("Arial", 12, "bold"))


# Manual screen update
screen.tracer(0)


# =========================
# DDA Line Drawing Algorithm
# =========================

def dda(x1, y1, x2, y2):
   

    dx = x2 - x1
    dy = y2 - y1

    steps = max(abs(dx), abs(dy))

    x_increment = dx / steps
    y_increment = dy / steps

    x = x1
    y = y1

    count = 0

    for i in range(steps + 1):

        t.penup()
        t.goto(round(x), round(y))
        t.dot(2, "red")
       

        count += 1

        if count % 1 == 0:
            screen.update()

        x = x + x_increment
        y = y + y_increment

    # =========================
    # Point Naming
    # =========================

    # First point = A
    t.penup()
    t.goto(x1 - 5, y1 + 5)
    t.write("A", font=("Arial", 12, "bold"))
    t.hideturtle()

    # Last point = B
    t.penup()
    t.goto(x2 + 5, y2 + 5)
    t.write("B", font=("Arial", 12, "bold"))
    t.hideturtle()

    screen.update()

        

    # Show remaining points
    screen.update()


dda(-200, -200, 200, 120)
# =========================
# Manual Input
# =========================

# x1 = int(input("Enter x1: "))
# y1 = int(input("Enter y1: "))
# x2 = int(input("Enter x2: "))
# y2 = int(input("Enter y2: "))


# # =========================
# # Function Call
# # =========================

# dda(x1, y1, x2, y2)


# Click window to close
screen.exitonclick()
t.hideturtle()
turtle.done()