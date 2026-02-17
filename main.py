from turtle import Screen
from ball import Ball
from paddle import Paddle
from scoreboard import Scoreboard
import time
screen = Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title("Pong Game")
screen.listen()

screen.tracer(0)
r_paddle = Paddle(x= 350 , y= 0 )
l_paddle = Paddle(x= -350, y= 0 )
ball = Ball()
scoreboard = Scoreboard()
game_loop = True

screen.onkeypress(fun= l_paddle.up,key="w")
screen.onkeypress(fun= l_paddle.down,key="s")
screen.onkeypress(fun= r_paddle.up,key="Up")
screen.onkeypress(fun= r_paddle.down,key="Down")

while game_loop:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()
    # Detect collision with wall
    if ball.ycor() > 275 or ball.ycor() < -275:
        ball.bounce_wall()
    # Detect collision with paddle
    if ball.xcor() > 320 and ball.distance(r_paddle) < 55 or  ball.xcor() < -320 and ball.distance(l_paddle) < 55:
        ball.bounce_paddle()
    # Detect when ball misses the right bounds
    if ball.xcor() > 380 :
        ball.restart_ball()
        scoreboard.l_point()
    # Detect when ball misses the left bounds
    if ball.xcor() < -380:
        ball.restart_ball()
        scoreboard.r_point()
screen.exitonclick()