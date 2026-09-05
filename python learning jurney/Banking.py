class Bank:
    def __init__(self):
        self.balance = 1
        
    def Deposit(self):
        add = int(input("enter amount: ")) 
        self.balance += add
        print(f"Rs:{add} added successfully...")
        
    def Withdraw(self):
        try:
            wid = int(input("enter amount: "))
            if wid > self.balance:
                print("Not Enough!...")
            else:
                self.balance -= wid
                print(f"Rs:{wid} successfully withdraw...")
        except ValueError:
            print("Retry...")
        except TypeError:
            print("type error!...")
            
    
    
    def Show(self):
        print(f"Your Balance is:{self.balance}")
        
b = Bank()       
while True:
    
    print("---Bank System---")
    print("1.Deposit")
    print("2.Withdraw")
    print("3.Check balance")
    print("4.Exit")
    
    try:
        ask = int(input("Choose option: ")) 
        if ask == 1:
            b.Deposit()
        elif ask == 2:
            b.Withdraw()
        elif ask == 3:
            b.Show()
        elif ask == 4:
            print("Closing...")
            break
        else:
            print("Invalid option...")  
    except ValueError:
        print("invalid...")
    except TypeError:
        print("TypeError")    