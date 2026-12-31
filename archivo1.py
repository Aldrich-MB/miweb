import turtle

pantalla = turtle.Screen()
pantalla.bgcolor("black")

t = turtle.Turtle()
t.speed(3)
t.color("red")
t.fillcolor("red")
t.begin_fill()

t.left(140)
t.forward(113)
for _ in range(200):
    t.right(1)
    t.forward(1)

t.left(120)
for _ in range(200):
    t.right(1)
    t.forward(1)

t.forward(112)
t.end_fill()

t.hideturtle()
t.penup()
t.setpos(0, -15)
t.color("white")
t.write("Hola", align="center", font=("Arial", 14, "bold"))

turtle.done()
