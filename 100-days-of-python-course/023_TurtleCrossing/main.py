import time
import random
from turtle import Screen

from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

ADD_CAR_PROBABILITY = .5

player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

screen.listen()

screen.onkey(key="space", fun=player.move)

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    car_manager.move_cars()
    screen.update()

    if random.random() < ADD_CAR_PROBABILITY:
        car_manager.add_car()

    if(player.check_has_finished()):
        car_manager.increase_speed()
        scoreboard.increase_level()

    if car_manager.detect_collision(player):
        game_is_on = False;

scoreboard.game_over()
screen.exitonclick()