import turtle as t 

tim = t.Turtle()
screen = t.Screen()


def move_forwards():
    tim.forward(10)

def move_backwards():
    tim.backward(10)

def turn_clockwise():
    tim.setheading(tim.heading() + 10)

def turn_counter_clockwise():
    tim.setheading(tim.heading() - 10)

def clear():
    tim.setposition(0, 0)
    tim.setheading(0)
    #screen.reset()
    tim.clear()

screen.listen()

screen.onkey(key="w", fun=move_forwards)
screen.onkey(key="s", fun=move_backwards)
screen.onkey(key="a", fun=turn_counter_clockwise)
screen.onkey(key="d", fun=turn_clockwise)
screen.onkey(key="c", fun=clear)

screen.exitonclick()