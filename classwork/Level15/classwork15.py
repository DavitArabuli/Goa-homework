
num1 = 20
num2 = int(input("guess the number :"))
while num2 != num1:
    if num2 < num1:
        print("too low")
    elif num2 > num1:
        print("too high")
    num2 = int(input("guess the number :"))
else:
    print("you win")
