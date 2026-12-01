class point:
    def __init__(self, x , y):
        self.x = x 
        self.y = y
class Rectangle:
    def __init__(self, lowerleft, upperright):
        self.lowerleft = lowerleft
        self.upperright = upperright
    def guess_condition(self,lowerleft, upperright):
            #[0] = x #[1] = y
            if lowerleft[0] <= x_value <= upperright[0] and lowerleft[1] <= y_value <= upperright[1] :
                return True
            else:
                return False

rechangle_value = Rectangle([1, 2], [4,6])
print(f"The value of lowerleft is x is {rechangle_value.lowerleft[0]} y is {rechangle_value.lowerleft[1]}")
print(f"The value of upperleft is x is {rechangle_value.upperright[0]} y is {rechangle_value.upperright[1]}")
#print(rechangle_value.lowerleft[0])

x_value = float(input("guess the value in the x: " ))
y_value = float(input("guess the value in the y: "))
point_value = point(x_value, y_value)