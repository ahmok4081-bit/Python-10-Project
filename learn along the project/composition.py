class Address:

    def __init__(self, city, country):
        self.city = city
        self.country = country


class Student:

    def __init__(self, name, address):
        self.name = name
        self.address = address

    def display(self):
        print("Name:", self.name)
        # their own parametor + .parameter of the other class
        print("City:", self.address.city)
        ## their own parametor + .parameter of the other class
        print("Country:", self.address.country)


address1 = Address("Phnom Penh", "Cambodia")

student1 = Student("Alex", address1)

student1.display()