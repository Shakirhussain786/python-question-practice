#Word Guessing Game
import random
Words = ["apple","banana","orange"]
Scramble = random.shuffle(Words)
Guess_Words = random.choice(Words)
chance = 0
GameOver = False

print(" ---- Game Start ----- ")
print("Guess the fruit...")
print("(apple) (banana) (orange) ")
print("Note: You Have Only 2 Chance to Guess")

while GameOver == False:
    
    Guess = input("Guess Fruit Name: ").lower()
    
    if Guess == Guess_Words:
        print("---Correct---")
        GameOver = True
        break
   
    else:
        print("retry!")   
        chance += 1
        if chance == 2:
            GameOver = True
            print("You Lose...")
            break
        else:
            print("last chance to guess")
       