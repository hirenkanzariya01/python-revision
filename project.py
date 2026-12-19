print("\n Welcome to the intractive personal data collector !")
print()
name = input("Please Enter your name :- ")
age = int(input("Please enter your age :- "))
height = float(input("Please enter your height in meters :- "))
fav = int(input("Please enter your Favourit numbar :-"))
print()

print("Thank You Here is the informaton We collected !")

print(
    "Name :- ", "( ", name, "Type :- ", type(name), "Memory Address :- ", id(name), " )"
)
print("Age :- ", "( ", age, "Type :- ", type(age), "Memory Address :- ", id(age), " )")
print(
    "Height :- ",
    "( ",
    height,
    "Type :- ",
    type(height),
    "Memory Address :- ",
    id(height),
    " )",
)
print(
    "Favorite :- ",
    "( ",
    fav,
    "Type :- ",
    type(fav),
    "Memory Address :- ",
    id(fav),
    " )",
)

print()
birth_year = 2026 - age
print("your birth year is approximility :", birth_year, "based on your age of", age)
