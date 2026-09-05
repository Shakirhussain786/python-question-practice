#words guess game
import random

words =["apple","mango","orange","banana"]
fruit =random.choice(words)


Game = True
while Game:
    print("Words Guess Game")
    try:
        ready = input("Are you ready to play(y/n)?:").lower()
    
        if ready == "y":
            print("Game start")
            length_words = len(fruit)
            guess = fruit[0]
            print("Hint: num of words is:",length_words)
            print("and 1st letter is:",guess)
            for i in range(length_words):
                print("-",end="")
            guess_word = input("enter words name:").lower()
            while guess_word != fruit:
                print("retry! ")
                print("Hint: num of words is:",length_words)
                print("and 1st letter is:",guess)
                guess_word = input("enter words name:").lower()
            if guess_word == fruit:
                print("Correct")
                continue
            else:
                print("retry! ")    
            
        elif ready == "n":
            print("closing...")
            break    
        else:
            print("closing...")
            break    
    
        
    