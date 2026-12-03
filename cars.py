from turtle import Turtle ,Screen
import random

class Cars():
    def __init__(self):
        super().__init__()
        self.car_list = []
        self.colors = ['red','green','blue']
        self.screen = Screen()
        self.lanes = [-220, -160, -100, -40, 20, 80, 140, 200, 260]
    def create(self):
        for i in range(5):
            used_lanes = []
            lane = random.choice(self.lanes)

            while lane in used_lanes:
                lane = random.choice(self.lanes)

            used_lanes.append(lane)
            rcar = Turtle()
            rcar.shape('square')
            rcar.shapesize(stretch_wid=1,stretch_len=2)
            rcar.color(random.choice(self.colors))
            rcar.penup()
            rcar.goto(380,lane)
            self.car_list.append(rcar)
    def spawn(self):
        if random.randint(1,6)==6:
            self.create()
    def vroom(self):
        for i in self.car_list[:]:
            i.setheading(180)
            i.forward(20)
            if i.xcor() < -420:
                i.hideturtle()
                self.car_list.remove(i)







