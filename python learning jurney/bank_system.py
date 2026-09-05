#ATM MACHINE 

balance = 0

def show_balance():
    print("___Your Balance___")
    print(f"Your balance is : {balance}")
    
def deposit():
    dep = int(input("Enter Your deposit amount : ")) 
    add = balance + dep
    print(f"\nRs:{dep} Balance added Successfully ")
    
def withdraw():
    wed = int(input("Enter your amount : ")) 
    total_bal = balance - wed
    print(f"Rs:{wed} successfuly withdraw")
    
def sending():
    num = int(input("enter sender number : ")) 
    send_m = int(input("enter your amount : ")) 
    print(f"Rs:{send_m} successfuly sended on {num} this number ")
    
    
def exit():
    print("bank account system are closed..." )
    
while(True):
    print("\n___Your Account___")    
    print("1.Show_balance")
    print("2.Withdraw")
    print("3.Deposit")
    print("4.Send")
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