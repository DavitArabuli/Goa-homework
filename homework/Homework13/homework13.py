# 1.
age = int(input("Entera your age> "))
if age < 18:
    print("You ar a minor!")
elif age >= 18 and age <= 64:
    print("You are an adult!")
else:
    print("You are asenior!")


# 2.
num1 = int(input("Enter first number> "))
num2 = int(input("Enter second number> "))
if num1 > num2:
    print(num1, "is bigger")
elif num1 < num2:
    print(num2, "is bigger")
else:
    print("Numbers are equal!")


# 3.
number1 = float(input("Enter first number> "))
number2 = float(input("Enter second number> "))
action = input("enter +,-,*,/ >  ")
if action == "+":
    print(number1 + number2)
elif action == "-":
    print(number1 - number2,)
elif action == "*":
    print(number1 * number2)
elif action == "/":
    if number2 != 0:
        print(number1 / number2)
    else:
        print("invalid")


# 4.
weather = input("Is the weather sunny, rainy or snowy?> ")
temp = int(input("Enter tempeture> "))
if weather == "sunny" and tenp > 25:
    print("Perfect weather for a walk!")
if weather == "rainy" or weather == "snowy":
    print("Bad weather for a walk !")
else:
    print("Normal weather")


# 5.
username = input("Enter your username> ")
password = input("Entrer your password> ")
Age = int(input("Enter your age> "))
if username == "admin" and password == "Adm1n_123" and Age >= 18:
    print("Full access granted!")
elif username == "admin" and password == "aAdm1m_123" and Age < 18:
    print("Limited access!")
else:
    print("Access denied")
