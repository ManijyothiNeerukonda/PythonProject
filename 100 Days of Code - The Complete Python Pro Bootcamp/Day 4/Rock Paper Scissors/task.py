import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

my_value=int(input("Enter your choice 0 for rock, 1 for paper, 2 for scissors : "))
values=[0, 1, 2]
length = len(values)
random_val=random.choice(values)
print(random_val)
if (my_value == 0 and random_val == 0) or (my_value == 2 and random_val == 2) or (my_value == 1 and random_val == 1):
    print("try again")
elif (my_value == 0 and random_val == 2) or (my_value == 2 and random_val == 1) or (my_value == 1 and random_val == 0) :
    print("I Win")
elif (my_value == 2 and random_val == 0) or (my_value==1 and random_val==2) or (my_value==0 and random_val==1) :
    print("I Lose")
else:
    print("I dont know")
