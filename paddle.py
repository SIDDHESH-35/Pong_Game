from turtle import Turtle

class Paddle(Turtle):
    def __init__(self,x,y):
        super().__init__()
        self.create(x,y)

    def create (self , new_x , new_y):
        self.setheading(90)
        self.shape("square")
        self.color("white")
        self.penup()
        self.resizemode("user")
        self.shapesize(stretch_len=5 ,stretch_wid=1 )
        self.goto(new_x,new_y)

    def up(self):
        self.forward(20)

    def down(self):
        self.backward(20)