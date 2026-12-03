from turtle import Screen
import time
from cars import Cars
from chick import Chick
from score import Score
score = Score()
screen = Screen()
car = Cars()
chick = Chick()
screen.setup(width=800, height=600)
screen.tracer(0)
game_is_on = True
screen.listen()
screen.onkey(chick.up, "Up")
screen.onkey(chick.down, "Down")
while game_is_on:
    car.spawn()
    screen.update()
    time.sleep(chick.speed)
    car.vroom()
    score.write_it()
    if chick.ycor() >= 280:
        chick.level_up()
        score.increase_score()
    for i in car.car_list:
        if chick.distance(i) < 20:
            game_is_on = False
            score.end_game()



screen.exitonclick()