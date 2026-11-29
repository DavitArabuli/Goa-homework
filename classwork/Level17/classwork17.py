# 1.
amo = int(input("how many number do yuou want> "))
x = 0
total = 0
while x < amo:
    num = float(input("Enter number> "))
    total = total + num
    x = x + 1
if amo > 0:
    full = total / amo
    print(full)
else:
    print("not entered")

# 2.
number = int(input("Enter> "))
x = 0
while x <= number:
    string = input("enter string> ")
    x = x + len(string)

print("you surpassed the number")

# 3.
a = int(input("Enter number> "))
b = len(str(input("Enter string> ")))
if a <= 0 or a > b:
    print("error")
else:
    print(b - a)


# num = int(input("Enter> "))
# print("hello world"[num])
