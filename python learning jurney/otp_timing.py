#otp expire check
import time
import random

password = random.randint(1000,9999) 
expire_time = 10

ask = input("type ok for otp:").lower()
if ask == "ok":
    print("Your otp is:",password) 
    start_time = time.time()
    try:
        check_otp = int(input("enter otp:"))
        end_time = time.time()
        if (end_time - start_time) > expire_time:
            print("Otp expired")
        
            
        elif check_otp == password:
            print("Otp verified...")
        else:
            print("incorrect otp")    
    except ValueError:
        print("invalid! otp")
        
            
else:
    print("invalid! please type ok")    
