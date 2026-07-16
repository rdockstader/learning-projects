from turtle import Turtle

ALIGNMENT = "center"
FONT = ("Courier", 20, "bold")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()

        self.pencolor("white")
        self.hideturtle()
        self.penup()
        self.goto(0, 280)

        self.score_left = 0
        self.score_right = 0
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"PLAYER: {self.score_left} | COMPUTER: {self.score_right}",
                   align=ALIGNMENT, font=FONT)
        
    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER", align=ALIGNMENT, font=FONT)


        

    def increase_score(self, is_left):
        if is_left:
            self.score_left += 1
        else:
            self.score_right += 1

        self.update_scoreboard()
        

