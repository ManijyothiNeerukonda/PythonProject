import random

friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]
length=len(friends)
if (length>0):
    print(friends[random.randint(0,length-1)])
else:
    print("no list")


print(random.choice(friends))


