import random
num =random.randint(1,10)
guess = None

while guess != num:
    guess =input("guess a number between 1 to 10 :") 
    guess =int(guess)
    if guess == num:
        print("Congratulations! you are won! ")
        break
    else:
        print("Nope, Sorry try again!") 
    if guess >= num:
            print("Hent num is less than 5")
    elif guess <= num:
                print("Hent num is greater than 5")