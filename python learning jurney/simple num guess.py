import random
Num = random.randint(1,50)
Guess = None

while Guess != Num:
    Guess = int(input("Guess a Number between 1 to 50 : ")) 
    Guess = int(Guess) 
    
    if Guess == Num :
        print("Congratulations! you won! ")
        break
    elif Guess > Num :
        print("Num is less Guess Again : ")  
    elif Guess < Num :
        print("Num is greater Guess Again : ") 
    else :
        print("Sorry! Guess Again")    