# Functions with input
#
# def greet_with_name(name,location):
#     print(f"Hello {name}")
#     print(f"How do you do {name}?")
#     print(f"I am from {location}")
#
#
# greet_with_name("Jack Bauer","London")
# greet_with_name(location="France",name="Krishna")

def calculate_love_score(name1,name2):
    true_count=0
    love_count=0
    name=(name1+name2).upper()
    for letter in name:
        if letter in "TRUE":
           true_count+=1


    for letter in name:
        if letter in "LOVE":
            love_count+=1


    print(true_count)
    print(love_count)
    truecount=str(true_count)
    lovecount=str(love_count)
    total=truecount+lovecount
    print(f"TOTAL {total}")


calculate_love_score("Angela Yu","Jack Bauer")