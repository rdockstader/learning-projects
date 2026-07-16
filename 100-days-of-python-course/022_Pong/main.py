from turtle import Screen
import time

from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard

pong_screen = Screen()
pong_screen.setup(height=600, width=800)
pong_screen.bgcolor("black")
pong_screen.title("Python Pong")
pong_screen.tracer(0)

# right side of screen
computer_paddle = Paddle(350)

# left side of screen
player_paddle = Paddle(-350)

ball = Ball()

scoreboard = Scoreboard()

pong_screen.listen()

pong_screen.onkey(key="Up", fun=player_paddle.move_up)
pong_screen.onkey(key="Down", fun=player_paddle.move_down)

pong_screen.onkey(key="e", fun=player_paddle.move_up)
pong_screen.onkey(key="d", fun=player_paddle.move_down)

# TODO: replace with computer logic
pong_screen.onkey(key="i", fun=computer_paddle.move_up)
pong_screen.onkey(key="k", fun=computer_paddle.move_down)

game_is_on = True
pong_screen.update()
time.sleep(2)
pong_screen.update()
while game_is_on:
    # time.sleep(0.1)
    ball.move()
    ball.detect_wall_collisions()
    ball.detect_paddle_collissions(player_paddle, is_left=True)
    ball.detect_paddle_collissions(computer_paddle)

    out_on_left = ball.detect_x_out_of_bounds()
    if out_on_left is not None:
        scoreboard.increase_score(out_on_left)
        ball.reset()


    pong_screen.update()
    

pong_screen.exitonclick()