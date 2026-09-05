class BankAccount():
    def __init__(self,name,Balance):
        self.name = name
        self.Balance = Balance
        
    def Deposit(self,amount):
        self.Balance += amount
        print("Deposit Successfully...")
    
    def withdraw(self,amount):
        if amount > self.Balance:
            print("insefetion Balance...")
        else:
            self.Balance -= amount
            print(f"Rs:{amount} successfully withdraw...")
            
    def CheckBalance(self):
        print("Your Balance is: ",self.Balance)
    
name =input("Enter Account Holder name: ")   
Balance =int(input("Set your Account Balance: "))

s1 =BankAccount(name, Balance)
while True:
    print("BankAccount")        
    print("1.Deposit")
    print("2.withdraw")        
    print("3.CheckBalance")
    print("4.exit")
    
    option = int(input("Choose One option: ")) 
    
    if option == 1:
       amount =int(input("Enter your Amount: ")) 
       s1.Deposit(amount)
    elif option == 2:
        amount =int(input("Enter your Amount: "))
        s1.withdraw(amount)
    elif option == 3:
        s1.CheckBalance()  
    elif option == 4:
        print("thank you...")    
        break
    else:
        print("Invalid option")    