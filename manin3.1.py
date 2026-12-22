
from random import randint
import turtle

class Point:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def falls_in_rectangle(self, rectangle):
        if rectangle.point1.x < self.x < rectangle.point2.x \
                and rectangle.point1.y < self.y < rectangle.point2.y:
            return True
        else:
            return False


point_object1 = Point(randint(0, 400), randint(0, 400))
point_object2 = Point(randint(10, 400), randint(10, 400))


class Rectangle:

    def __init__(self, point1, point2):
        self.point1 = point1
        self.point2 = point2

    def area(self):
        return (self.point2.x - self.point1.x) * \
               (self.point2.y - self.point1.y)


class grapic_user_interface(Rectangle):

    def draw(self, myturtle):
        width = self.point2.x - self.point1.x
        height = self.point2.y - self.point1.y

        myturtle.penup()
        myturtle.goto(self.point1.x - 200, self.point1.y - 150)
        myturtle.pendown()

        myturtle.forward(width)
        myturtle.left(90)
        myturtle.forward(height)
        myturtle.left(90)
        myturtle.forward(width)
        myturtle.left(90)
        myturtle.forward(height)
rectangle = grapic_user_interface(point_object1, point_object2)
class GUI_point(Point):
    def draw(self, canvas, size = 5, color = 'red'):
        canvas.penup()
        canvas.goto(self.x, self.y)
        canvas.pendown()
        canvas.dot(size, color)



print("Rectangle Coordinates: ",
      rectangle.point1.x, ",",
      rectangle.point1.y, "and",
      rectangle.point2.x, ",",
      rectangle.point2.y)

user_point = GUI_point(float(input("Guess x: ")), float(input("Guess y: ")))
user_area = float(input("Guess rectangle area: "))
print("Your point was inside rectangle: ",
      user_point.falls_in_rectangle(rectangle))

print("Your area was off by: ",
      rectangle.area() - user_area)
############################
myturtle = turtle.Turtle()
rectangle.draw(myturtle)
user_point.draw(myturtle)
turtle.done()

