#ATM MACHINE 

balance = 0

def show_balance():
    global balance
    print("___Your Balance___")
    print(f"Your balance is : {balance}")
    
def deposit():
    global balance 
    dep = int(input("Enter Your deposit amount : ")) 
    balance += dep
    print(f"\nRs:{dep} Balance added Successfully ")
    
def withdraw():
    global balance
    amount = int(input("Enter your amount : ")) 
    if amount > balance:
        print("Sorry!")
        print("Your balance is :",balance)
    else:
        balance -= amount
        print(f"Rs:{amount} successfuly withdraw")
    
def sending():
    global balance
    num = int(input("enter sender number : ")) 
    send_m = int(input("enter your amount : ")) 
    if send_m > balance:
        print("sorry,You balance is: ",balance)
    else:
        balance -= send_m    
        print(f"Rs:{send_m} successfuly sended on {num} this number ")
    
    
def exit():
    print("bank account system are closed..." )
    
while(True):
    print("___Your Account___")    
    print("1.Show_balance")
    print("2.Withdraw")
    print("3.Deposit")
    print("4.Send Money")
    print("5.Exit")
    choice = int(input("Choice One Option : ")) 
    
    if choice == 1:
        show_balance()
    elif choice == 2:
        withdraw()   
    elif choice == 3:
        deposit()
    elif choice == 4:
        sending()
    elif choice == 5:
        exit()    
        break
    else:
        print("not in list")   