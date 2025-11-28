print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
age = int(input("What is your age? "))

if height >= 120:
    if age <=12:
        print("pay 5$")
    elif age<=18:
        print("pay 8$")
    else:
        print("pay 10$")
else:
    print("Sorry you have to grow taller before you can ride.")
