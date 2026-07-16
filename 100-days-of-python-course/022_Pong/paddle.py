from turtle import Turtle

MOVE_AMOUNT = 20
PADDLE_Y_LIMIT = 250

class Paddle(Turtle):

    def __init__(self, x_pos):
        super().__init__()
        self.penup()
        self.shape("square")
        self.shapesize(stretch_wid=1, stretch_len=5)
        self.color("white")
        self.left(90)
        self.setpos(x_pos, 0)

    def move_up(self):
        if self.ycor() <= PADDLE_Y_LIMIT:
            self.forward(MOVE_AMOUNT)

    def move_down(self):
        if self.ycor() >= -PADDLE_Y_LIMIT:
            self.backward(MOVE_AMOUNT)