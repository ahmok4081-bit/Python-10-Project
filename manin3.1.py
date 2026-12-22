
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


point_object1 = Point(randint(0, 9), randint(0, 9))
point_object2 = Point(randint(10, 19), randint(10, 19))


class Rectangle:

    def __init__(self, point1, point2):
        self.point1 = point1
        self.point2 = point2

    def area(self):
        return (self.point2.x - self.point1.x) * \
               (self.point2.y - self.point1.y)


class grapic_user_interface(Rectangle):

    def draw(self, myturtle):
        myturtle.penup()
        myturtle.goto(50, 75)
        myturtle.pendown()

        myturtle.forward(100)
        myturtle.left(90)
        myturtle.forward(150)
        myturtle.left(90)
        myturtle.forward(100)
        myturtle.left(90)
        myturtle.forward(150)


rectangle = grapic_user_interface(point_object1, point_object2)

myturtle = turtle.Turtle()

rectangle.draw(myturtle)

print(rectangle.area())

print("Rectangle Coordinates: ",
      rectangle.point1.x, ",",
      rectangle.point1.y, "and",
      rectangle.point2.x, ",",
      rectangle.point2.y)

user_point = Point(float(input("Guess x: ")), float(input("Guess y: ")))
user_area = float(input("Guess rectangle area: "))

print("Your point was inside rectangle: ",
      user_point.falls_in_rectangle(rectangle))

print("Your area was off by: ",
      rectangle.area() - user_area)

turtle.done()
