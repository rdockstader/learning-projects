import turtle
import random

turtle.colormode(255)
timothy = turtle.Turtle()
timothy.speed("fastest")

def get_random_color():
    r = (random.randint(0, 255))
    g = (random.randint(0, 255))
    b = (random.randint(0, 255))
    return (r, g, b)

for deg in range(0, 361, 5):
    timothy.color(get_random_color())
    timothy.setheading(deg)
    timothy.circle(50)

my_screen = turtle.Screen()
print(my_screen.canvheight)
my_screen.exitonclick()