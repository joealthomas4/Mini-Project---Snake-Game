from turtle import Screen, Turtle
from scoreboard import Scoreboard
from snake import Snake
from food import Food
import time
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Joeal's Snake Game")
screen.tracer(0) # turns off the animation

snake = Snake()
food = Food()
scoreboard = Scoreboard()
screen.listen() # listens for keyboard input
screen.onkey(snake.up,"Up")
screen.onkey(snake.down,"Down")
screen.onkey(snake.left,"Left")
screen.onkey(snake.right,"Right") 

game_is_on = True
while game_is_on:
    screen.update() # updates the screen with the new snake segments
    time.sleep(0.1) # adds a delay to make the snake move slower
    snake.move() # moves the snake forward by one segment

    # Detect collision with food
    if snake.segments[0].distance(food) < 15:
        food.refresh() # moves the food to a new random location
        snake.extend() # adds a new segment to the snake
        scoreboard.increase_score() # increases the score by 1
        
    # Detect collision with wall
    if snake.segments[0].xcor() > 280 or snake.segments[0].xcor() < -280 or snake.segments[0].ycor() > 280 or snake.segments[0].ycor() < -280:
        game_is_on = False
        scoreboard.game_over()

    # Detect collision with tail
    for segment in snake.segments[1:]:
        if snake.segments[0].distance(segment) < 10:
            game_is_on = False
            scoreboard.game_over()

screen.exitonclick()

