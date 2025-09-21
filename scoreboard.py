from turtle import Turtle
FONT = ("Courier", 24, "normal")

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.level=1
        self.penup()
        self.write_level()
        self.hideturtle()

    def write_level(self):
        self.clear()
        self.goto(-285, 270)
        self.write(f"Level: {self.level}", align="left", font=FONT)

    def update_level(self):
        self.level+=1
        self.write_level()

    def game_over(self):
        self.goto(0,0)
        self.write("GAME OVER", align="center", font=FONT)


