"""Rainbow spiral animation. Run on desktop Python with turtle support."""
import turtle
import colorsys

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Hypnotic Rainbow Spiral")
screen.setup(900, 700)
pen = turtle.Turtle()
pen.speed(0)
pen.width(2)
turtle.colormode(1.0)

for i in range(360):
    pen.pencolor(colorsys.hsv_to_rgb(i / 360, 1, 1))
    pen.forward(i * 0.4)
    pen.left(59)

pen.hideturtle()
screen.mainloop()
