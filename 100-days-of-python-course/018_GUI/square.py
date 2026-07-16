import turtle
import random

turtle.colormode(255)
timothy = turtle.Turtle()
timothy.shape("turtle")



# draw a square
# for _ in range(4):
#     timothy.forward(100)
#     timothy.right(90)
    
# draw a dashed line
# for _ in range(50):
#     timothy.penup()
#     timothy.forward(10)
#     timothy.pendown()
#     timothy.forward(10)

# draw a bunch of different shapes
def get_random_color():
    r = (random.randint(0, 255))
    g = (random.randint(0, 255))
    b = (random.randint(0, 255))
    return (r, g, b)


for i in range(3, 11):
    angle = 360.0 / i
    timothy.color(get_random_color())
    for _ in range(i):
        timothy.forward(100)
        timothy.right(angle=angle)


my_screen = turtle.Screen()
print(my_screen.canvheight)
my_screen.exitonclick()