from turtle import *
import math

speed(0)
bgcolor("black")
color("red")

def heart_x(t):
    return 15 * math.sin(t) ** 3

def heart_y(t):
    return (12 * math.cos(t)
            - 5 * math.cos(2 * t)
            - 2 * math.cos(3 * t)
            - math.cos(4 * t))

for i in range(600):
    t = i / 100 * math.pi
    goto(heart_x(t) * 20, heart_y(t) * 20)

hideturtle()
done()