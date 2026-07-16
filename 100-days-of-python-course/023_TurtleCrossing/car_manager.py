import random

from car import Car


COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager:
    
    def __init__(self):
        self.move_distance = STARTING_MOVE_DISTANCE
        self.cars = []

    def increase_speed(self):
        self.move_distance += MOVE_INCREMENT

    def move_cars(self):
        for car in self.cars[:]:
            car.forward(self.move_distance)
            if car.xcor() < -350:
                car.clear_car()
                self.cars.remove(car)
                print("car removed!")

    def add_car(self):
        car = Car()
        car.color(random.choice(COLORS))
        y_val = random.randrange(-250, 251, 20)
        car.goto(320, y_val)
        self.cars.append(car)

    def detect_collision(self, turtle):
        for car in self.cars:
            if car.check_collision(turtle):
                return True


        