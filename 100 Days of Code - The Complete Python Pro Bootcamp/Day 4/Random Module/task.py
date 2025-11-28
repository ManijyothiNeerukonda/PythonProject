import random
# random_value=random.randint(1,10)
# print(random_value)
#
# random_number_0_to_1= random.random()
# print(random_number_0_to_1)
#
# random_float=random.uniform(0,10)
# print(random_float)

random_value = random.randint(1,100)
print(random_value)
if (random_value%2==0):
    print("Heads")
else:
    print("Tails")