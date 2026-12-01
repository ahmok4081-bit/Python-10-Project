
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Rectangle:
    def __init__(self, lowerleft, upperright):
        self.lowerleft = lowerleft
        self.upperright = upperright

    def guess_condition(self, point):
        if (self.lowerleft[0] <= point.x <= self.upperright[0]
            and self.lowerleft[1] <= point.y <= self.upperright[1]):
            return True
        else:
            return False

    def area(self):
        return ((self.upperright[0] - self.lowerleft[0])
                * (self.upperright[1] - self.lowerleft[1]))


# Create a rectangle
rectangle_value = Rectangle([1, 2], [4, 6])

# Display rectangle coordinates
print(f"Lower-left: {rectangle_value.lowerleft}")
print(f"Upper-right: {rectangle_value.upperright}")

# Get user input
x_value = float(input("Guess the value of x: "))
y_value = float(input("Guess the value of y: "))
input_the_area = float(input("Guess the area: "))

# Create a point object
point_value = Point(x_value, y_value)

# Check whether the point is inside the rectangle
if rectangle_value.guess_condition(point_value):
    print("Congratulations! Your point is inside the rectangle.")
else:
    print("Sorry! Your point is outside the rectangle.")

# Calculate and compare area
actual_area = rectangle_value.area()

if input_the_area == actual_area:
    print("Your area is correct!")
else:
    print("Your area is off by", abs(actual_area - input_the_area))
