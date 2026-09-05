import random

def show():
    if option == 1:
        print("\t-----------")
        print("\t X |    |   ")
        print("\t   |    |   ")
        print("\t   |    |   ")
    elif option == 2:
        print("\t-----------")
        print("\t   |  X |   ")
        print("\t   |    |   ")
        print("\t   |    |   ")
    elif option == 3:
        print("\t-----------")
        print("\t   |    | X ")
        print("\t   |    |   ")
        print("\t   |    |   ")
    elif option == 4:
        print("\t-----------")
        print("\t   |    |   ")
        print("\t X |    |   ")
        print("\t   |    |   ")
    elif option == 5:
        print("\t-----------")
        print("\t   |    |   ")
        print("\t   |  X |   ")
        print("\t   |    |   ")
    elif option == 6:
        print("\t-----------")
        print("\t   |    |   ")
        print("\t   |    | X ")
        print("\t   |    |   ")
    elif option == 7:
        print("\t-----------")
        print("\t   |    |   ")
        print("\t   |    |   ")
        print("\t X |    |   ")   
    elif option == 8:
        print("\t-----------")
        print("\t   |    |   ")
        print("\t   |    |   ")
        print("\t   |  X |   ")
    elif option == 9:
        print("\t-----------")
        print("\t   |    |   ")
        print("\t   |    |   ")
        print("\t   |    | X ")    
        
    else:
        print("choose Only 1 to 9!")
        
def check():
    list = []
    if option == 1:
        list.append(1)
    elif option == 2:
        list.append(2) 
    elif option == 3:
        list.append(3) 
    elif option == 4:
        list.append(4) 
    elif option == 5:
        list.append(5) 
    elif option == 6:
        list.append(6) 
    elif option == 7:
        list.append(7)             
    elif option == 8:
        list.append(8) 
    elif option == 9:
        list.append(9) 
               


print("\t-----------")
print("\t  |    |   ")
print("\t  |    |   ")
print("\t  |    |   ")

while True:
    try:
        option = int(input("choice 1 to 9:")) 
        ai = random.randint(1, 9)
        if ai  == option:
            pass
        check()
        show()
        
    except ValueError:
        print("invalid choice") 
       