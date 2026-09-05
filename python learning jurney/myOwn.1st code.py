#phone num checking my own code
print("Checking Phone Number") 
k =("Checking Phone Number") 
Phone =(input("enter your phone number :")) 

while len(Phone) != 11:
    print("Phone number must be 11 digits ")
    Phone =(input("enter your phone number :")) 
    
if (Phone[0] == "0") and (Phone[1] == "3"):
    print(k)
else:
    print("num must be start with 03")   
    Phone =(input("enter your phone number :")) 
    
if (Phone[2] == "5") and (Phone[3] == "5"):
    print("Nice You are SCOM User ")
if (Phone[2] == "4"):
        print("Nice You are Telenor User") 
else:
    print("I think your are not SCOM and Telenor user")           
        
print(f"Your Phone Num is {Phone}")        