import turtle

screen = turtle.Screen()
screen.setup(1000, 700)
screen.bgcolor("white")
screen.title("Koch Snowflake Transformation")

t = turtle.Turtle()
t.speed(0)
t.pensize(2)


# =========================
# Koch Curve
# =========================
def Koch(length, depth):

    if depth == 0:
        t.forward(length)

    else:
        Koch(length / 3, depth - 1)
        t.left(60)

        Koch(length / 3, depth - 1)
        t.right(120)

        Koch(length / 3, depth - 1)
        t.left(60)

        Koch(length / 3, depth - 1)


# =========================
# Depth
# =========================
depth = 1

# চাইলে manual input
# depth = int(input("Enter depth: "))


# =========================
# Write Title and Depth
# =========================
writer = turtle.Turtle()
writer.hideturtle()
writer.penup()

# Title
writer.goto(0, 300)
writer.write(
    "Koch Snowflake",
    align="center",
    font=("Arial", 20, "bold")
)

# Depth
writer.goto(0, 270)
writer.write(
    "Depth = " + str(depth),
    align="center",
    font=("Arial", 14, "normal")
)


# =========================
# Starting Position
# =========================
t.penup()
t.goto(-200, 100)
t.pendown()


# =========================
# Draw Snowflake
# =========================
for i in range(3):
    Koch(400, depth)
    t.right(120)


t.hideturtle()
turtle.done()