from turtle import Turtle
class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.color("black")
        self.penup()
        self.score = 1
    def write_it(self):
        self.speed("fastest")
        self.goto(0, 260)
        self.pendown()
        self.write(f"Level = {self.score}", align="center", font=("Courier", 24, "normal"))
    def increase_score(self):
        self.clear()
        self.score += 1
    def end_game(self):
        self.penup()
        self.goto(0, 0)
        self.write("Game Over", align="center", font=("Courier", 24, "normal"))
