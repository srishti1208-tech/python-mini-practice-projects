import random

players = ["dev" , "tanishq" , "srishti" , "riya"]

print("the random shuffle of the palyers")
# print(random.shuffle(players))
random.shuffle(players)
print(players)


print("random choice of only one player")
print(f"{random.choice(players)} deals first")
