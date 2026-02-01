from turtle import Turtle

FONT = "Arial"
FONTSIZE = 24
FONTTYPE = "bold"

class Score(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        self.penup()
        self.color ("white")
        self.goto(x=0,y=260)
        self.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
        self.write(f"Score: {self.score}",False,"center",(FONT,FONTSIZE,FONTTYPE))

    def get_point(self):
        self.score += 1
        self.clear()
        self.update_scoreboard()

    def game_over(self):
        self.goto(x=0,y=0)
        self.write("GAME OVER.", False, "center",(FONT,FONTSIZE,FONTTYPE))