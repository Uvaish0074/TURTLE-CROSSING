from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager(Turtle):
    def __init__(self, move_distance=STARTING_MOVE_DISTANCE):
        super().__init__("square")
        self.penup()
        self.shapesize(stretch_len=2, stretch_wid=1)
        self.color(COLORS[random.randint(0,5)])
        self.y = random.randrange(-260,280,10)
        self.goto(300,self.y)
        self.move_distance = move_distance

    def move(self):
        if self.xcor() > -320:
            self.backward(self.move_distance)

    def level_up(self):
        self.move_distance += MOVE_INCREMENT


