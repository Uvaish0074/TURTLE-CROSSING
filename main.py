import time
import random
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
screen.listen()

player = Player()
car = CarManager()
cars = [car]
score = Scoreboard()

screen.onkeypress(player.move, 'Up')

last_spawn_time = time.time()
next_spawn_delay = random.uniform(1.0, 1.5)

game_is_on = True
while game_is_on:
    for car in cars:
        car.move()
        if player.distance(car) < 30:
            score.game_over()
            game_is_on = False

    time.sleep(0.1)
    screen.update()
    current_time = time.time()

    if current_time - last_spawn_time >= next_spawn_delay:
        car = CarManager(cars[0].move_distance)
        cars.append(car)
        last_spawn_time = current_time
        next_spawn_delay = random.uniform(1.0, 1.5)  # Pick a new random wait time

    if player.ycor() > 280:
        score.increase_score()
        player.reset_player()
        for car in cars:
            car.level_up()


screen.exitonclick()