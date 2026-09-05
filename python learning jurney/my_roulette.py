#Roulette Game
import random

balance = 100

    
def Check_amount(am):   
    if am < balance:
        pass
    else:
        print("Not enough ...")    

while True:
    print("\t---Roulette---")
    for i in range(1,37):
        print(i,end="•")  
    try:
        bet = int(input("\nEnter a num for bet:"))  
        if bet >36:
            print("Invalid...")
            continue
        elif bet <0:
            print("invalid")   
            continue
            
        amount = int(input("Enter amount:")) 
        
        
        guess = random.randint(1,36)
        print(guess)
        if guess == bet:
            print("---Win---")
            bet_sum = amount * 36
            balance += bet_sum
            continue
        else:
            print("Lose...")  
            balance -= amount
            print(f"Num{guess}:win")
            print(f"your balance is:{balance}")
            
    except ValueError:
        print("invalid..!")    
        continue
        
    