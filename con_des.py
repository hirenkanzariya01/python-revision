# class School:
#     def __init__(self, name):
#         self.name = name

#     def get_name(self):
#         print(self.name)


# s = School("S P School")
# s.get_name()


class abcd:
    def __init__(self):
        self.__balence = 35000

    def get_balence(self):
        print("My Balence :- ", self.__balence)

    def set_balence(self, deposite):
        self.__balence = self.__balence + deposite
        print("new_balence- ", self.__balence)

    def withdrow(self, withdrow):
        self.__balence = self.__balence - withdrow
        print("new_balence- ", self.__balence)

    # def __del__(self):
    #     print("Destructure is call")
    #     print(self.balence)
    #     self.balence = 0
    #     print(self.balence)


money = int(input("Enter widthrow Amount:- "))

a = abcd()
a.withdrow(money)
