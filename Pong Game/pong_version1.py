import turtle

class GameScreen:

    def __init__(self):
        self.screen = turtle.Screen()
        self.screen.setup(width=800, height=600)
        self.screen.bgcolor("black")
        self.screen.title("Pong Game")
        self.screen.tracer(0)


game = GameScreen()

class Paddle:

    #no need constructure
        def __init__(self, X, Y, width, height):
          self.X = X
          self.Y = Y
          self.width = width
          self.height = height

          self.paddle = turtle.Turtle()
          self.create_paddle()
        def create_paddle(self):
          self.paddle.shape("square")
          self.paddle.color("white")
          self.paddle.penup()
          self.paddle.shapesize(
          stretch_wid=self.height,
          stretch_len=self.width
        )
          self.paddle.goto(self.X, self.Y)
        def paddle_movment():
             pass
paddle_left = Paddle(-350,0,1,5)
paddle_right = Paddle(350,0,1,5)  

game.screen.update()

turtle.mainloop()