from turtle import Turtle
import random
colors = ["red", "green", "blue", "yellow", "orange", "purple"]

class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.penup()
        self.color(random.choice(colors))
        self.shapesize(stretch_wid=0.5, stretch_len=0.5)
        self.speed(0)
        self.refresh()

    def refresh(self):
        random_x = random.randint(-280, 280)
        random_y = random.randint(-280, 280)
        self.color(random.choice(colors))
        self.goto(random_x, random_y)