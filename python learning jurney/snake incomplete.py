#snake game
import random

ladder ={
    1:18,
    2:4, 
    3:7, 
    4:9, 
    5:24, 
    8:29, 
    13:35, 
    17:41, 
    28:44, 
}
snake_bite ={
    12:2, 
    15:10, 
    20:6, 
    49:5, 
    38:21
}

player1 = 0
player2 = 0

turn = 0
while True:
    #for player1 turn
    if turn %2 == 0:
        try:
            dice = int(input("enter 1 for dice:")) 
            if dice == 1:
                num = random.randint(1,6)
                pos1 = num + player1
                if player1 in ladder:
                    print("Claimed by ladder")
                    print(f"Position = {player1 +ladder[pos1]}")
                else:
                    player1 += num
                
                
                print(f"Your Position:{num}")
        except ValueError:
            print("type Only 1!")
            continue
        
        
    else:
        roll = random.randint(1,6)
        player2 += roll
        print(f"Ai Position:{player2}")
        
    turn += 1    