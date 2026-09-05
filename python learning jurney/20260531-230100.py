class ATM:
    def __init__(self,password,balance=0):
        self.password = password
        self.balance = balance
        self.send = []
        self.receive = []
        
    def History(self):
        print("Sended Amount",self.send)
        print("receive amount",self.receive)
        
    def Chek_pin(self):
        enter_pin = int(input("Enter your password: "))
        if enter_pin == self.password:
            return True
        else:
            print("Incorrect password!") 
            return False   
    
    def deposit(self):
        if self.Chek_pin():
            amount = int(input("Enter Amount: "))
            self.balance += amount
            print("Deposit successfully...")
            print("Your balance is: ",amount)
            self.send.append(amount)
            
    def withdraw(self):
        if self.Chek_pin():
            amount = int(input("Enter amount: ")) 
            if amount > self.balance:
                print("Insufficient balance...")
            elif amount <= self.balance:
                self.balance -= amount
                print("Withdraw successfully...")  
                print("Now, your balance is: ",self.balance)
                receive.append(amount)
            else:
                print("invalid choice")    
     
    def CheckBalance(self):
        if self.Chek_pin():
            print("Your balance is: ",self.balance)
            
password = int(input("Set your password: ")) 
a1 = ATM(password)        
while True:
    print("___ATM-Mechine___")
    print("1.deposit")
    print("2.withdraw")
    print("3.CheckBalance")
    print("4.History")
    print("5.Exit")
    
    option = int(input("choose One option: ")) 
    
    if option == 1:
        a1.deposit()
    elif option == 2:
        a1.withdraw() 
    elif option == 3:
        a1.CheckBalance()
    elif option == 4:
        a1.History()
    elif option == 5:
        print("Thanks for use...") 
        break    
    else:
        print("Invalid Option")       
        