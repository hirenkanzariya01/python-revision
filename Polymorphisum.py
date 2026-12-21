# ? Polymorphisum -- > Same Method name but different output

# ? Method over loding
# def calculate(*args):
#     total = 0
#     for i in args:
#         total = total + i
#     return total

# print(calculate(10, 20, 14, 6))


# ? method overriding
class Aminal:
    def sound(self):
        print("Animal Make Sound ")

    def Eat():
        print("Animal Eat")


class Dog(Aminal):

    def sound(self):
        super().sound()
        print("Dog Break")


class Cat(Aminal):
    def sound():
        print("Cat Meaww")


# print(issubclass(Cat, Aminal))

# def helper_function(object):
#     return object.sound()

# helper_function(Dog)

d = Dog()
d.sound()
