from random import randint
 
class Point:
 
    def __init__(self, x, y):
        self.x = x
        self.y = y
    # the this method take the rectangle object as a argument
    def falls_in_rectangle(self, rectangle):
            # generate number menual Number  generate number
        if rectangle.point1.x < self.x < rectangle.point2.x \
                and rectangle.point1.y < self.y < rectangle.point2.y:
            return True
        else:
            return False
                #if rectangle.point1.x
point_object1 = Point(randint(0, 9), randint(0, 9))
point_object2 = Point(randint(10, 19), randint(10, 19))

 
class Rectangle:
 
    def __init__(self, point1, point2):
        self.point1 = point1
        self.point2 = point2
 
    def area(self):
        return (self.point2.x - self.point1.x) * \
               (self.point2.y - self.point1.y)
 
 
# Create rectangle object
# One class contains an object created from another class.
####The paramater value here is depend on what ever the value of the onject of the class Point
rectangle = Rectangle(point_object1, point_object2)
 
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
