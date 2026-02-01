from turtle import Turtle, Screen
import time
from snake import Snake
from food import Food
from scoreboard import Score

screen = Screen()
screen.tracer(0)
# Create the snake using OOP
snake = Snake()
food = Food()
score = Score()

# Screen set up
screen.setup(600,600) # Size 600x600
screen.bgcolor("black")
# Turn keybidings
screen.listen()
screen.onkey(snake.up,"Up")
screen.onkey(snake.down,"Down")
screen.onkey(snake.right,"Right")
screen.onkey(snake.left,"Left")

# Set movement forward while game is on
game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()

# Detecting collision with food
    if snake.head.distance(food) < 15:
        food.refresh()
        snake.extend()
        score.get_point()

# Detecting collision with wall
    if snake.head.xcor() > 280 or snake.head.xcor() < -280 or snake.head.ycor() > 280 or snake.head.ycor() < -280:
        game_is_on = False
        score.game_over()

# Detect colision with snake body
    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            game_is_on = False
            score.game_over()


screen.exitonclick()