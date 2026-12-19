# ? Single inheritance

# class Father:
#     property = "Bike, Home , Car"

#     def shop():
#         print("This is shop method")


# class Son(Father):
#     name = "Raju"


# f = Father
# print(f.property)
# f.shop()

# s = Son
# print(s.property)
# s.shop()


# ? multipal inheritance
# class deposite:
#     def dep():
#         print("Money Deposite Successfully")


# class withDrow:
#     def withD():
#         print("Money withdrow Successfully")


# class Recharge:
#     def rec():
#         print("Recharge Successfully")


# class google_pay(Recharge, withDrow, deposite):
#     def g_p():
#         print("This is my child class which is google pay ")


# gp = google_pay
# gp.withD()
# gp.dep()


# ? multi level inheritance


# class pion:
#     p_name = "raju kaka"
#     salary = 25000
#     p_id = "p_1234"


# class Clark(pion):
#     c_name = "Rohit"
#     salary = 35000
#     c_id = "c_123456"

#     def get_data(self):
#         return self.c_name, self.salary, self.c_id, pion.salary, pion.p_name


# class Manager(Clark):
#     b_name = "rajkot"
#     M_id = "m_123"
#     salary = 85000


# class Boss(Manager):
#     revenue = 350000
#     c_name = "xyx.pvt"


# b = Boss
# print(b.salary)

# c = Clark()
# print(c.get_data())
