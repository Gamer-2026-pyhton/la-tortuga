import turtle
import colorsys

# Configuración inicial
t = turtle.Turtle()
t.speed(1000000000000000000000000000000000000)
turtle.bgcolor("black")
turtle.title("Espiral psicodélica")

# parametros de color
n = 36
h = 0
t.width(2)

# Dibujo de la figura
for i in range(1000000000000000):
    c = colorsys.hsv_to_rgb(h, 1, 1)
    h += 1/n
    t.color(c)
    t.forward(i * 3 / n + i)
    t.left(59)
    t.circle(i * 0.3, 60)

turtle.done()