import random
import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

cars=[]
number_of_cars=random.randint(10,20)
screen = Screen()
screen.setup(width=600, height=600)
screen.title("Crossy Turtle")
screen.tracer(0)
player=Player()
scoreboard=Scoreboard()
car_manager=CarManager()

screen.listen()
screen.onkey(player.move_up, "Up")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    car_manager.generate_car()
    car_manager.move_cars()

    if player.ycor()>=280:
        player.reset()
        scoreboard.update_level()
        car_manager.increase_speed()
    for car in car_manager.cars:
        if player.distance(car)<=20:
            scoreboard.game_over()
            game_is_on=False

screen.exitonclick()