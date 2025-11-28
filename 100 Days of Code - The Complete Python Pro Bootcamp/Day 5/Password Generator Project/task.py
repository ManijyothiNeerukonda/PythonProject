import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v',
           'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R',
           'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

#easy
# password=""
# for i in range(nr_letters):
#     random_letter = random.choice(letters)
#     password += random_letter
# for i in range(nr_symbols):
#     random_symbol = random.choice(symbols)
#     password += random_symbol
# for i in range(nr_numbers):
#     random_number = random.choice(numbers)
#     password += random_number
# print(password)

#hard
# values = [letters, numbers, symbols]
# password = ""
# count_list = [nr_letters, nr_symbols, nr_numbers]
# print(count_list)
# for number in range(0, len(count_list)):
#
#     random_word = random.choice(values)
#     letters_len=nr_letters
#     for word in random_word:
#        if word == letters:
#           for i in range(nr_letters):
#             random_letter = random.choice(letters)
#             password += random_letter
#        elif word == numbers:
#           for i in range(nr_numbers):
#             random_number = random.choice(numbers)
#             password += random_number
#        elif word == symbols:
#           for i in range(nr_symbols):
#             random_symbol = random.choice(symbols)
#             password += random_symbol
#        else:
#         print("Sorry, you have to provide letters, numbers, symbols.")
#
# print(password)

password_list=[]
password = ""
for i in range(nr_letters):
    random_letter = random.choice(letters)
    password_list += random_letter
for i in range(nr_symbols):
    random_symbol = random.choice(symbols)
    password_list += random_symbol
for i in range(nr_numbers):
    random_number = random.choice(numbers)
    password_list += random_number
print(password_list)
random.shuffle(password_list)
print(password_list)
for char in password_list:
    password += char

print(password)