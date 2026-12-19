# oop Object Oriented Programming
# ? 4 Pillars

# --> class (code's blue print methods ,attributes)
# -- > object  -> real copy of class

# 1. Encaplution -->
# 2. Inheritance  -->
# 3. Polymorphisum -->
# 4. Abstraction -->


# ? create class
# class my_class:
#     name = "hiren"
#     education = "Msc it "

#     def get_info(self):
#         print("Name :- ", self.name)
#         print("Education :- ", self.education)


# class school:
#     student = 450
#     school_name = "IPS School"
#     Principal_name = "J.P.Patel"


# ? create object
# m_c = my_class()

# ? access attributes from class through object
# m_c.get_info()


# ? Encaplution
class bank:
    def __init__(self, b, n, a):
        self.__balence = b
        self.name = n
        self.number = a

    def get_info(self):
        # print("Name :- ", self.name)
        print("Balence :- ", self.__balence)
        # print("Number :- ", self.number)


b = bank(20000, "raju", 1234)
# b.get_info()

# print(b.number)
# print(b.name)
# print(b.__balence)

# b.get_info()