import turtle
import math
import random

screen = turtle.Screen()
screen.bgcolor("black")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

colors = [
    "red", "orange", "yellow", "green",
    "cyan", "blue", "purple", "pink", "white"
]

scale = 10
center_x = 0
center_y = 0

for i in range(200):
    angle = math.pi * 2 * i / 200

    x = 16 * (math.sin(angle) ** 3) * scale
    y = (
        13 * math.cos(angle)
        - 5 * math.cos(2 * angle)
        - 2 * math.cos(3 * angle)
        - math.cos(4 * angle)
    ) * scale

    # Draw line from center
    t.penup()
    t.goto(center_x, center_y)
    t.pendown()

    t.color(random.choice(colors))
    t.goto(x, y)

    # Draw star
    t.penup()
    t.goto(x, y)
    t.color(random.choice(colors))
    t.write("★", align="center", font=("Arial", 10, "bold"))

turtle.done()