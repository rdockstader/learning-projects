from turtle import Turtle

Y_BUFFER_DIST = 40
X_BUFFER_DIST = 30

class Car(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.setheading(180)
        self.shapesize(stretch_wid=1, stretch_len=2)
        self.penup()

    def clear_car(self):
        self.clear()

    def check_collision(self, turtle):
        if self.distance(turtle) < X_BUFFER_DIST and self.obj_in_same_lane(turtle):
            return True
        
        return False
    
    def obj_in_same_lane(self, obj):
        car_y = self.ycor()
        obj_y = obj.ycor()
        diff = car_y - obj_y
        if -Y_BUFFER_DIST < diff < Y_BUFFER_DIST:
            return True
        
        return False
