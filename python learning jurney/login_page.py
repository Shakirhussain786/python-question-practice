#Login page 
#Code write date 12 July at 11 pm
account_info = []

def login():
    try:
        number = input("Enter phone num:").lower()
        while len(number) != 11:
            print("Num length error...!")
            number = input("Enter phone num:")
            
        password = input("Enter your pass:").lower()
        while len(password) < 6:
            print("code len must be 6 digit..!")
            password = input("Enter your password:").lower()
        if number not in account_info:
            print("\nAccount Not Found...!")
        else:
            print("\nAccount Found")
            print("Login Successful...")    
    except TypeError:
        print("invalid...!")    
    except ValueError:
        print("invalid...!")    
        
def new():
    print("Creating new account ")
    number = input("Enter phone num:").lower()
    while len(number) != 11:
        print("Num length must 11 digit...!")
        number = input("Enter phone num:")
           
    
    password = input("Enter your pass:").lower()
    while len(password) < 6:
        print("password length must be 6 digit at least.!")
        password = input("Enter your password:").lower()
    
    account_info.append(number)
    account_info.append(password)
    
    print("\nAccount Created Successfully...")

def delete():
    attempt = 5
    number = input("Enter phone num:").lower()
    while len(number) != 11:
        print("Num length must 11 digit...!")
        number = input("Enter phone num:")
        
    if number not in account_info:
        print(f"there is no account \nwith this number:{number}...!")
    
    else:
        while attempt > 0:
            password = input("Enter your password:").lower()
            if password in account_info:
                say = input("Do you want to delete?(yes/no):").lower()
                if say == "yes":
                    account_info.remove(number)
                    account_info.remove(password)
                    print("Account Deleted successfully...")
                    break
                elif say == "no":
                    print("Account delete process canceled...")   
                    break
                else:
                    print("invalid type...!")    
            else:
                attempt -= 1
                print(f"Now you have Only {attempt} attempt!")
                continue        
    if attempt == 0:
        print("Try after a moment...!")

    
while True:
    print("\n   LOGIN PAGE")
    print("1.Login Account ")
    print("2.Create New account ")
    print("3.Delete Account ")
    
    try:
        select = int(input("\nChoices option:")) 
        
        if select == 1:
            login()
        elif select == 2:
            new()
        elif select == 3:
            delete()
        else:
            print("invalid choice..")          
    
    except TypeError:
        print("invalid type...!")    
        continue
    except ValueError:
        print("invalid...!")    
        continue
    