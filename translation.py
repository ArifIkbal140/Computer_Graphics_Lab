import turtle

screen = turtle.Screen()
screen.setup(1000, 700)
screen.title("Translation")
t = turtle.Turtle()
t.speed(3)
t.pensize(2)

# X-Y axis
t.penup(); t.goto(-300,0); t.pendown(); t.goto(300,0); t.write(" X", font=("Arial", 12, "bold"))
t.penup(); t.goto(0,-250); t.pendown(); t.goto(0,250); t.write(" Y", font=("Arial", 12, "bold"))

A = [(50,30), (200,30), (125,150)]

def draw(P,c):
    t.color(c)
    t.pensize(3)
    t.penup()
    t.goto(P[0])
    t.pendown()

    for p in P[1:]+[P[0]]: 
        t.goto(p)

    names = ["A", "B", "C"]

    for i in range(len(P)):
        t.penup()
        t.goto(P[i])
        t.dot(8, c)

        t.goto(P[i][0] + 15, P[i][1] + 8)
        t.write(names[i], font=("Arial", 12, "bold"))

draw(A,"black")

tx,ty = 150,100
B = [(x+tx,y+ty) for x,y in A]

draw(B,"blue")
t.hideturtle()
turtle.done()