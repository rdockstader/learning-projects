from turtle import Turtle
import random

COLORS = ["purple", "red", "orange"]

class Food(Turtle):

    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.penup()
        self.shapesize(stretch_len=0.5, stretch_wid=0.5)
        self.refresh_location()
        

    def refresh_location(self):
        rand_x = random.randrange(-280, 280, 10)
        rand_y = random.randrange(-280, 280, 10)
        self.goto(rand_x, rand_y)
        self.color(random.choice(COLORS))
