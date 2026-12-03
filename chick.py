from turtle import Turtle
class Chick(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.penup()
        self.goto(0,-280)
        self.setheading(90)
        self.speed = 0.1
    def up(self):
        self.forward(20)

    def down(self):
        self.backward(20)

    def level_up(self):
        self.goto(0,-280)
        self.speed *= 0.9



