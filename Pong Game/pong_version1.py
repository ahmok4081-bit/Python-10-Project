
import turtle


class Paddle:

    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        

        self.paddle = turtle.Turtle()
        self.create_paddle()

    def create_paddle(self):
        # a square is 20x20, so divide by 20 to get the stretch
        self.paddle.shape("square")
        self.paddle.color("white")
        self.paddle.shapesize(stretch_wid=self.height / 20,
                              stretch_len=self.width / 20)
        self.paddle.penup()
        self.paddle.goto(self.x, self.y)

    def move_up(self):
        self.y += 20
        self.paddle.sety(self.y)

    def move_down(self):
        self.y -= 20
        self.paddle.sety(self.y)
 ########### my idea       
    def gap_between_paddle(self, GAP = 30, screen_wide = 400 ):
        self.GAP = GAP
        self.screen_wide = screen_wide
        return self.screen_wide / 2 - self.GAP - self.width / 2
# screen = turtle.Screen()
# screen.setup(width=800, height=600)
# screen.bgcolor("black")



left_paddle = Paddle(-1, 0, 20, 100)
right_paddle = Paddle(1, 0, 20, 100)
#use method



######### gap of the paddle
right_paddle.x = right_paddle.gap_between_paddle()
right_paddle.paddle.setx(right_paddle.x)
left_paddle.x = -left_paddle.gap_between_paddle()
left_paddle.paddle.setx(left_paddle.x)
# screen.listen()
# screen.onkeypress(left_paddle.move_up, "w")
# screen.onkeypress(left_paddle.move_down, "s")
# screen.onkeypress(right_paddle.move_up, "Up")
# screen.onkeypress(right_paddle.move_down, "Down")

# screen.mainloop()

class GameScreen:

    def __init__(self):
        self.screen = turtle.Screen()
        self.screen.setup(width=800, height=600)
        self.screen.bgcolor("black")
        self.screen.listen()
        self.screen.onkeypress(left_paddle.move_up, "w")
        self.screen.onkeypress(left_paddle.move_down, "s")
        self.screen.onkeypress(right_paddle.move_up, "Up")
        self.screen.onkeypress(right_paddle.move_down, "Down")
        self.screen.mainloop()

game = GameScreen()

# left_paddle = Paddle(-350, 0, 1, 5)
# right_paddle = Paddle(350, 0, 1, 5)

# game.screen.update()

