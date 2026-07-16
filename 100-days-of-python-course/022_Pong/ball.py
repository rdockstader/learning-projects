from turtle import Turtle
import random

MOVE_AMOUNT = 1.0
MOVE_SPEED_INC_FACTOR = 0.15
MOVE_SPEED_INC_PROBABILITY = 0.75
PADDLE_DISTANCE = 50
PADDLE_COL_SCREEN_POS = 325
WALL_POS = 290
X_OUT_OF_BOUNDS = 350

class Ball(Turtle):

    def __init__(self):
        super().__init__()
        self.penup()
        self.shape("circle")
        self.color("white")
        self.x_dir = 1.0
        self.y_dir = 1.0
        self.movement_multiplier = 1.0
    
    def get_move_amount(self):
        return MOVE_AMOUNT * self.movement_multiplier

    def move(self):
        x_pos = self.xcor() + (self.get_move_amount() * self.x_dir)
        y_pos = self.ycor() + (self.get_move_amount() * self.y_dir)

        self.goto(x_pos, y_pos)
  
    def detect_wall_collisions(self):
        # detect top and bottom wall collision
        if self.ycor() >= WALL_POS or self.ycor() <= -WALL_POS:
            self.y_dir *= -1

    def detect_paddle_collissions(self, paddle, is_left=False):
        if (self.distance(paddle) < PADDLE_DISTANCE
                and ((is_left and self.xcor() < -PADDLE_COL_SCREEN_POS)
                or self.xcor() > PADDLE_COL_SCREEN_POS)):
            
            self.x_dir *= -1

            if random.random() < MOVE_SPEED_INC_PROBABILITY:
                self.movement_multiplier += MOVE_SPEED_INC_FACTOR
                print("speed increased")

    def detect_x_out_of_bounds(self):
        ### Return true if is on left side, false if is on right, None if neither
        if self.xcor() > X_OUT_OF_BOUNDS:
            return True
        elif self.xcor() < -X_OUT_OF_BOUNDS:
            return False
        
        return None
        

    def reset(self):
        self.home()
        self.x_dir *= -1
        self.y_dir *= -1
        self.movement_multiplier = 1.0
