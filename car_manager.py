import random
from turtle import Turtle
COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager:
    def __init__(self):
        self.cars=[]
        self.move_distance = STARTING_MOVE_DISTANCE

    def generate_car(self):
        create=random.randint(1,6)
        if create==1:
            car=Turtle("square")
            car.color(random.choice(COLORS))
            car.shapesize(stretch_len=2)
            car.penup()
            car.goto(300, random.randint(-250, 250))
            car.seth(180)
            self.cars.append(car)

    def move_cars(self):
        for car in self.cars:
            car.forward(self.move_distance)

    def increase_speed(self):
        self.move_distance+=MOVE_INCREMENT






