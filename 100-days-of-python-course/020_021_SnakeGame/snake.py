import turtle as t

NEW_BODY_OFFSET = 10
MOVEMENT_PIXELS = 10

class Snake():
    
    def __init__(self):
        self.body = []
        self.movement_x = 10
        self.movement_y = 0

        for _ in range(3):
            self.add_body_section()
        
        self.head = self.body[0]

        

    def add_body_section(self):
        x_pos = 0
        y_pos = 0
        if self.body:
            last_square = self.body[-1]
            x_pos = last_square.xcor() - NEW_BODY_OFFSET
            y_pos = last_square.ycor()

        new_square = t.Turtle()
        new_square.penup()
        new_square.shape("square")
        new_square.color("white")
        new_square.shapesize(0.5, 0.5)
        new_square.setpos(x_pos, y_pos)

        self.body.append(new_square)

    def move(self):
        for i in range(len(self.body)-1, 0, -1):
            sq = self.body[i]
            next_sq = self.body[i-1]
            sq.setpos(next_sq.xcor(), next_sq.ycor())
        
        self.head.setpos(self.head.xcor() + self.movement_x, 
                self.head.ycor() + self.movement_y)

    def turn_north(self):
        if self.movement_y == 0:
            self.movement_x = 0
            self.movement_y = MOVEMENT_PIXELS

    def turn_south(self):
        if self.movement_y == 0:
            self.movement_x = 0
            self.movement_y = -MOVEMENT_PIXELS

    def turn_east(self):
        if self.movement_x == 0:
            self.movement_x = MOVEMENT_PIXELS
            self.movement_y = 0

    def turn_west(self):
        if self.movement_x == 0:
            self.movement_x = -MOVEMENT_PIXELS
            self.movement_y = 0

                



    