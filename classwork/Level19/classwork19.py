string = input("Enter string> ")
x = input("Enter string> ")
yes = False
index = 0
good = 0
while not yes:
    y = (string[index])
    index += 1
    if y == x:
        good += 1
    print(good)


text = input("Enter string> ")
x = input("Enter string> ")

y = 0
good = 0
while good < len(text):
    y = (string[index])


text = input("Enter text: ")
x = input("Enter character: ")

y = 0
count = 0

while y < len(text):
    if text[y] == x:
        count += 1
    y += 1

print(count)
