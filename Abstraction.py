# ? what is Abstraction ?
# --- Hide internal logic
# --- user can see what but can not see how ?
# --- Follow rules from parent class to child class

# from abc import abstractmethod, ABC


# class RBI(ABC):
#     def __init__(self):
#         pass

#     @abstractmethod
#     def rate():
#         print("Rate method")

#     @abstractmethod
#     def loan():
#         pass


# class SBI(RBI):
#     def __init__(self, r):
#         self.r = r

#     def deposite():
#         print("Deposite method")

#     def withdrow():
#         print("Withdrow method")

#     def rate(self):
#         print("SBI Interest Rate :- ", self.r)

#     def loan():
#         pass


# s = SBI(7.5)
# s.rate()


from abc import abstractmethod, ABC


class Shape(ABC):
    @abstractmethod
    def area():
        pass

    @abstractmethod
    def perimeter():
        pass


class Rectangle(Shape):
    def __init__(self, height, width):
        self.height = height
        self.width = width

    def area(self):
        print("Area of Rectangle :- ", (self.height * self.width))

    def perimeter(self):
        print("Perimeter of Ractangle :- ", 2 * (self.height + self.width))


class Circle(Shape):
    def __init__(self, radias):
        self.radias = radias

    def area(self):
        print("Area of Circle :- ", 3.14159265 * (self.radias * self.radias))

    def perimeter(self):
        print("Perimeter of Circle :- ", 2 * (3.14 * self.radias))


rac = Rectangle(10, 20)
rac.perimeter()

circle = Circle(100)
circle.perimeter()
