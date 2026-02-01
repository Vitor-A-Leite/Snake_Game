from turtle import Turtle
import random
XPOS = 270
YPOS = 270

class Food(Turtle):

    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("blue")
        self.penup()
        self.speed("fastest")
        self.shapesize(stretch_len=0.5,stretch_wid=0.5)
        random_x = random.randint(-XPOS,XPOS)
        random_y = random.randint(-YPOS,XPOS)
        random_position = (random_x, random_y)
        self.goto(random_position)

    def refresh(self):
        random_x = random.randint(-XPOS,XPOS)
        random_y = random.randint(-YPOS,YPOS)
        random_position = (random_x, random_y)
        self.goto(random_position)      