import random


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def guess_condition(self, lowerleft, upperright):
        return (
            lowerleft[0] <= self.x <= upperright[0]
            and lowerleft[1] <= self.y <= upperright[1]
        )


class Rectangle:
    def __init__(self, lowerleft, upperright):
        self.lowerleft = lowerleft
        self.upperright = upperright


x_values = sorted(random.sample(range(1, 5), 2))
y_values = sorted(random.sample(range(2, 7), 2))
rectangle = Rectangle(
    [x_values[0], y_values[0]],
    [x_values[1], y_values[1]],
)
print(f"Lower-left: {rectangle.lowerleft}")
print(f"Upper-right: {rectangle.upperright}")

x_value = float(input("Guess the value of x: "))
y_value = float(input("Guess the value of y: "))
point_value = Point(x_value, y_value)

print(
    "Your point is inside the rectangle."
    if point_value.guess_condition(rectangle.lowerleft, rectangle.upperright)
    else "Your point is outside the rectangle."
)
