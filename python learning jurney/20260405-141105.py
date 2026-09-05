#bank Account Deposit & withdraw system
Balance = 0
Account_password = 78600
while True:
    print("___Bank Account___") 
    print("1.Withdraw Money\n2.Deposit Money\n3.Veiw Balance\n4.Exit")
    choice =int(input("Choose Any Option: ")) 
    
    if choice == 1:
        ask =int(input("Enter your password: "))
        if ask == Account_password:
            print("Correct Password")
            withdraw = int(input("Enter Your Amount: ")) 
            if withdraw > Balance:
                print("Amount not in your Account")
                print("Your total Balance is :",Balance)
            elif withdraw < Balance:
                print(f"Rs:{withdraw} Successfully Withdraw ")
                Balance -= withdraw
        else:
            print("Wrong password")
        
    elif choice ==2:
        add =int(input("Enter Your Deposit Amount:")) 
        print(f"Rs:{add} Successfully Deposit")
        Balance += add
        
    elif choice == 3:
        print(f"Your Total Balance is :{Balance}")
        
    elif choice == 4:
        print("Program are Closed...")   
        break
    else:
       print("Option not in list! choose Again...")     
        #to be continued.... 