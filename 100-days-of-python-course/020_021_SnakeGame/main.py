from turtle import Screen
import time

from snake import Snake
from food import Food
from scoreboard import Scoreboard

COLLISION_DIST_BUFFER = 8
FRAME_DELAY = 0.08
BORDER_PIXEL_NUM = 290

screen = Screen()
snake = Snake()
food = Food()
scoreboard = Scoreboard()

screen.setup(width=605, height=605)
screen.bgcolor("black")
screen.title("Python Snake Game")
screen.listen()
screen.tracer(0)

# WASD mapping
screen.onkey(key="w", fun=snake.turn_north)
screen.onkey(key="s", fun=snake.turn_south)
screen.onkey(key="a", fun=snake.turn_west)
screen.onkey(key="d", fun=snake.turn_east)

# Arrow key mapping
screen.onkey(key="Up", fun=snake.turn_north)
screen.onkey(key="Down", fun=snake.turn_south)
screen.onkey(key="Left", fun=snake.turn_west)
screen.onkey(key="Right", fun=snake.turn_east)

time.sleep(1)
game_over = False
while not game_over:
    
    time.sleep(FRAME_DELAY)

    snake.move()
    if snake.head.distance(food) < COLLISION_DIST_BUFFER:
        snake.add_body_section()
        food.refresh_location()
        scoreboard.increase_score()

    if (snake.head.xcor() > BORDER_PIXEL_NUM or
       snake.head.xcor() < -BORDER_PIXEL_NUM or
       snake.head.ycor() > BORDER_PIXEL_NUM or
       snake.head.ycor() < -BORDER_PIXEL_NUM):
        scoreboard.game_over()
        game_over = True

    for segment in snake.body[1:]:
        if segment.distance(snake.head) < COLLISION_DIST_BUFFER:
            scoreboard.game_over()
            game_over = True
            break
    
    screen.update()
            




screen.exitonclick()