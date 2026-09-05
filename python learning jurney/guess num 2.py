import random
CorrectAnswer =random.randint(1,100)
GameOver = False

while GameOver == False:
    
    playerGuess =int(input("Guess a number b/w 1 to 100 : "))
    
    if playerGuess == CorrectAnswer:
        campareAnser = "Right"
        GameOver = True
        break
    elif playerGuess  >  CorrectAnswer:
        campareAnser = "High"
        GameOver = True
    elif playerGuess < CorrectAnswer:
        campareAnser = "low"
        GameOver = True
        
    if campareAnser ==  "Right" :
        print("Congratulations! You won! ")
    elif campareAnser == "High" :
        print("too high! Guess Again !")
    elif campareAnser == "low"  :
        print("too low! Guess Again !")
    else:
        print("try again")