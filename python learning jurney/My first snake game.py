# Creating snack dicing game
import random #for guess 1 to 6 a random num

ladder = {1:20,5:26,13:29,20:60,30:80,40:90,50:94,55:98,60:70,71:83}
Snake =  {21:2,25:5,30:15,48:23,57:44,68:52,77:66,84:61,92:59,99:19}
pos1 = 0
pos2 = 0
def mov(pos):
    dice = random.randint(1,6)
    print(f"Dice : {dice}")
    pos = pos + dice
    if pos in Snake:
        print("Bitten By Snake 🐍")
        pos = Snake[pos]
        print(f"position : {pos}")
    elif pos in ladder:
        print("Climbing by ladder🈷️")
        pos = ladder[pos]
        print(f"position : {pos}")
    else:
        print(f"position : {pos}")   
    print("\n")
    return pos
while True:
    A =input("Player 1 enter \"A\" to throw dice") 
    pos1 = mov(pos1)
    if pos1 >= 100:
        print("GAME OVER!!!\n PLAYER 1 WIN")
        break
    
    B =input("Player 2 enter \"B\" to throw dice") 
    pos2 = mov(pos2)
    if pos2 >= 100:
        print("GAME OVER!!!\n PLAYER 2 WIN")
        break    