import turtle

# =========================
# Screen Setup
# =========================

screen = turtle.Screen()
screen.setup(1000, 700)
screen.bgcolor("white")
screen.title("Bresenham")

t = turtle.Turtle()
t.speed(4)
t.pensize(2)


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
# Traditional Bresenham
# =========================

def bresenham(x1, y1, x2, y2):
    t.penup()
    t.goto(x1 + 5, y1 + 5)
    t.write("A", font=("Arial", 12, "bold"))
    # Step 1: Calculate dx and dy
    dx = x2 - x1
    dy = y2 - y1

    # Step 2: Initial decision parameter
    p = 2 * dy - dx

    # Step 3: Starting point
    x = x1
    y = y1

    # For counting points
    count = 0

    # Draw first point
    t.penup()
    t.pensize(2)
    t.goto(x, y)
    t.dot(3, "red")
    t.hideturtle()

    count += 1
    
    # Step 4: Repeat until x reaches x2
    while x < x2:

        # Always increase x
        x = x + 1

        # If p < 0 → E pixel
        if p < 0:

            # y remains same
            p = p + 2 * dy

        # If p >= 0 → NE pixel
        else:

            # increase y
            y = y + 1

            p = p + 2 * dy - 2 * dx

        # Draw selected point
        t.penup()
        t.pensize(2)
        t.goto(x, y)
        t.dot(2, "red")
        t.hideturtle()

        count += 1

        # Every 5 points update screen
        if count % 2 == 0:
            screen.update()
    t.penup()
    t.goto(x2 + 5, y2 + 5)
    t.write("B", font=("Arial", 12, "bold"))
    # Show remaining points
    screen.update()


# =========================
# Function Call
# =========================

bresenham(-200, -200, 200, 120)
bresenham(-200, -120, 200, 200)

# x1 = int(input("Enter x1: "))
# y1 = int(input("Enter y1: "))
# x2 = int(input("Enter x2: "))
# y2 = int(input("Enter y2: "))


# =========================
# Function Call
# =========================

# bresenham(x1, y1, x2, y2)
t.hideturtle()
screen.exitonclick()
turtle.done()