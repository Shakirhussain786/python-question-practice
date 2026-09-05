import random
Toss = random.randint(1,2)

print("1.Head\n  OR\n2.Tail")
player1 =input("Chose Head or Tail: ")

if player1 == "1":
    print("You Choose Head")
if player1 == "2":
    print("You Choose tail")
    
print(Toss)
if Toss == 1:
    pass
    print("Head\nyou win")
if Toss == 2:
    pass
    print("Tail\nyou win") 