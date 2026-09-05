import random

words = ["apple,banana,orange,pizza,mango"]

guess = random.choice(words)

def start():

    print("game started...")
    for i in range(len(words)):
        print("_")
    print(f"hint:word length {len(guess)}")

    test = input("guess the word:").lower()
    if test == guess:
        print("correct...")
        print("1.yes")
        print("2.no")
        ask = int(input("want to play again?"))
        if ask == "yes":
            start()
        else:
            pass
        




def report():
    pass

def hint():
    pass





while True:
    print("wellcome to word guess game")
    print("1.start ")
    print("2.report ")
    print("3.hints ")
    print("4.exit ")

    option = int(input("Choose any option:"))

    if option == 1:
        start()
    elif option == 2:
        report()
    elif option == 3:
        hints()
    elif option == 4:
        print("game over...")
        break
    else:
        print("invalid choice...1")


