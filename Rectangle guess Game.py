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


rectangle = Rectangle([1, 2], [4, 6])
random_x = random.randint(rectangle.lowerleft[0], rectangle.upperright[0])
random_y = random.randint(rectangle.lowerleft[1], rectangle.upperright[1])
print(f"Random point: ({random_x}, {random_y})")

x_value = float(input("Guess the value of x: "))
y_value = float(input("Guess the value of y: "))
point_value = Point(x_value, y_value)

print(
    "Your point is inside the rectangle."
    if point_value.guess_condition(rectangle.lowerleft, rectangle.upperright)
    else "Your point is outside the rectangle."
)
