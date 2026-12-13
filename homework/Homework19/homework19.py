# 1.
# def ფუნქცია არის კოდის ბლოკი, რომელსაც ვქმნით ერთხელ და ვიყენებთ მრავალჯერ.
# შექმნისას უბრალოდ ინახება მეხსიერებაში, ხოლო სახელით გამოძახებისას ასრულებს შიგნით ჩაწერილ კოდს და return-ით გვიბრუნებს შედეგს.


# 2.
def check_number():
    num = int(input("Enter number> "))
    if num % 2 != 0:
        print(num, "is odd.")
    elif num == 0:
        print(num, "is zero.")
    else:
        print(num, "is even.")


check_number()


# 3.
def sum_of_digits():
    numbers = str(58392)
    full = 0
    index = 0
    while index < len(numbers):
        digit = int(numbers[index])
        full += digit
        index += 1
    print(full)

# def sum_of_digits():
#     number =58392
#     total = 0
#     while number > 0:
#         digit = number % 10
#         total += digit
#         number //= 10
#     print(f"ციფრების ჯამი: {total}")

# sum_of_digits()


sum_of_digits()


# 4.
def divisible_numbers():
    num1 = 1
    count = 0
    while num1 < 200:
        if num1 % 3 == 0 and num1 % 5 == 0:
            print(num1, " is divisible by 3 and 5")
            count += 1
        elif num1 % 3 != 0 and num1 % 5 != 0:
            print(num1, "is not divisible by 3 or 5")
        else:
            print(num1, "is only divisible by one of them")
        num1 += 1
    print("Total count is", count)


divisible_numbers()


# 5.
def even_digit_char():
    word = "Hello, my name is Ben and my last name is Dover"
    index = 0
    result = ""
    while index < len(word):
        if index % 2 == 0 and index != 0:
            result += word[index]
        index += 1
    print(result)


even_digit_char()
