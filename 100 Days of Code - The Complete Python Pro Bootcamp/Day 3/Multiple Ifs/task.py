print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
totalbill=0

if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age? "))
    if age <= 12:
        totalbill=5
        print("Please pay $5.")
    elif age <= 18:
        totalbill = 7
        print("Please pay $7.")
    else:
        totalbill = 12
        print("Please pay $12.")

    wants_photo = input("Would you like to see the photo? (Y/N) ")
    if wants_photo == "Y":
        totalbill+=3
        print(f"Your total bill is ${totalbill}")
else:
    print("Sorry you have to grow taller before you can ride.")
