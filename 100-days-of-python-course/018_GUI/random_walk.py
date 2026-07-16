import turtle
import random

turtle.colormode(255)
timothy = turtle.Turtle()
timothy.shape("turtle")

timothy.speed(6)
timothy.width(8)

def get_random_color():
    r = (random.randint(0, 255))
    g = (random.randint(0, 255))
    b = (random.randint(0, 255))
    return (r, g, b)

def get_random_angle():
    angles = [0, 90, 180, 270]
    return random.choice(angles)

for _ in range(100):
    timothy.color(get_random_color())
    timothy.setheading(get_random_angle())
    timothy.forward(25)


my_screen = turtle.Screen()
print(my_screen.canvheight)
my_screen.exitonclick()