import turtle as t 
import random

colors = ["red", "orange", "yellow", "green", "blue", "purple"]
start_x = -240
finish_x = 240

screen = t.Screen()

screen.setup(width=500, height=400)
user_bet = screen.textinput(title="Make your bet", 
                 prompt="Which turtle will win the race? enter a color: ")

turtles = []

start_y = -150

for i in range(6):
    new_turtle = t.Turtle(shape="turtle")
    new_turtle.penup()
    new_turtle.color(colors[i])
    new_turtle.goto(x=start_x, y=start_y)
    turtles.append(new_turtle)
    start_y += 60

winning_color = ""
while winning_color == "":
    for turtle in turtles:
        move_dist = random.randint(0, 10)
        turtle.forward(move_dist)
        if turtle.position()[0] >= finish_x:
            winning_color = turtle.color()[0]

if user_bet.lower() == winning_color.lower():
    print(f"You picked right, {winning_color} won!!")
else:
    print(f"Sorry, {winning_color} won. You guessed wrong.")

screen.exitonclick()