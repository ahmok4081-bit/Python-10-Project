from random import randint
import turtle
class Point:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def falls_in_rectangle(self, rectangle):
        # point1.x and point2.x is python  generate code
        if rectangle.point1.x < self.x < rectangle.point2.x \
                and rectangle.point1.y < self.y < rectangle.point2.y:
            return True
        else:
            return False


class Rectangle:

    def __init__(self, point1, point2):
        self.point1 = point1
        self.point2 = point2

    def area(self):
        # composition .x .y from another class constructor
        return (self.point2.x - self.point1.x) * \
               (self.point2.y - self.point1.y)
# we are going to diaplay what ever the reandom value to draw our ractangle
# first I am go ing to inherrite from the Rectangle method because It already the value that was 
# random we will use turtle
class drawRectangle(Rectangle):
    # we are going to create the (action) for our drawing
    def draw(self):
        myturtle = turtle.Turtle()

        myturtle.penup()
        myturtle.goto(self.point1.x, self.point1.y)
        myturtle.pendown()


        myturtle.forward(self.point2.x - self.point1.x)
        myturtle.left(90)
        myturtle.forward(self.point2.y - self.point1.y)
        myturtle.left(90)
        myturtle.forward(self.point2.x - self.point1.x)
        myturtle.left(90)
        myturtle.forward(self.point2.y - self.point1.y)
        # point (x , y)
point1 = Point(randint(-150, 0), randint(-100, 0))
point2 = Point(point1.x + randint(50, 150),
               point1.y + randint(50, 150))
# point1 and point2 is not the paramator of it own it is the object of the class point
#and because it 
rectangle = drawRectangle(point1, point2)
rectangle.draw()
turtle.done()

# Print rectangle coordinates
print("Rectangle Coordinates: ",
      rectangle.point1.x, ",",
      rectangle.point1.y, "and",
      rectangle.point2.x, ",",
      rectangle.point2.y)

# Get point and area from user
user_point = Point(float(input("Guess x: ")), float(input("Guess y: ")))
user_area = float(input("Guess rectangle area: "))

# Print out the game result
print("Your point was inside rectangle: ", user_point.falls_in_rectangle(rectangle))
print("Your area was off by: ", rectangle.area() - user_area)