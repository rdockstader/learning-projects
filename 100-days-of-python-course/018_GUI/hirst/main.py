import turtle
import random

turtle.colormode(255)
timothy = turtle.Turtle()
timothy.shape("turtle")

timothy.speed("fastest")


color_list = [
    (138, 175, 187), (29, 56, 48), (194, 208, 218), (66, 100, 92), (217, 209, 198), (113, 89, 70), 
    (216, 208, 214), (61, 40, 26), (139, 175, 167), (180, 157, 134), (75, 111, 119), (42, 76, 68), 
    (192, 213, 207), (166, 202, 210), (98, 144, 137), (168, 204, 198), (96, 142, 149), (29, 55, 57), 
    (184, 189, 206), (206, 193, 171), (95, 51, 38), (74, 66, 46), (40, 75, 78), (146, 128, 102), 
    (189, 179, 187), (195, 187, 197), (157, 117, 104), (207, 186, 179), (66, 34, 35), (69, 60, 61)]

timothy.penup()
for i in range(-5, 6):
    for j in range(-5, 6):
        timothy.setposition(j*50, i*50)
        timothy.color(random.choice(color_list))
        timothy.dot(10)
        


my_screen = turtle.Screen()
my_screen.exitonclick()