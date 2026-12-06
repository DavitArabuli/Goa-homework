# 1.
word = input("Enter string> ")
character = len(word)
while character > 0:
    print(word)
    character -= 1


# 2.
num = int(input("Enter number> "))
while num != 0:
    if num < 0:
        print(num)
        num += 1
    else:
        print(num)
        num -= 1
print(num)


# 3.
string = input("Enter string> ")
index = 0
length = len(string)
while index < length:
    print(string[index])
    index += 1


# 4.
full = 0
count = 0
while count < 10:
    num = int(input("Enter number> "))
    if num > 0 and num % 2 == 0:
        print(num, "is positive and even")
    elif num > 0 and num % 2 != 0:
        print(num, "is positive and odd")
    elif num < 0 and num % 2 == 0:
        print(num, "is negative and even")
    elif num < 0 and num % 2 != 0:
        print(num, "is negative and odd")
    else:
        print(num, "is zero")
    full += num
    count += 1
if full > 0 and full % 2 == 0:
    print(full, "is positive and even")
elif full > 0 and full % 2 != 0:
    print(full, "is positive and odd")
elif full < 0 and full % 2 == 0:
    print(full, "is negative and even")
elif full < 0 and full % 2 != 0:
    print(full, "is negative and odd")
else:
    print(full, "is zero")


# 5.
target = 21
guessed = False
while not guessed:
    num1 = int(input("Enter number> "))
    if num1 > target:
        print("Too high!")
    elif num1 < target:
        print("Too low!")
    else:
        print("You win!")
        guessed = True


# 6.
full = 1000
exit = False
while not exit:
    act = input("How can I help you? > ")
    if act == "check balance":
        print("Your balence is, full")
    elif act == "deposit":
        deposit = int(input("how much would you like to deposit? > "))
        print("Your new balace is", full + deposit)
        full += deposit
    elif act == "withdraw":
        withdraw = int(input("how much would you like to withdraw? > "))
        if withdraw <= full:
            print("Your new balance is", full - withdraw)
        else:
            print("!!!Error!!! you are too poor!")
    elif act == "exit":
        print("Bank closed")
        exit = True
    else:
        print("Error. try again!")
