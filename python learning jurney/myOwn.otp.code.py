import random
import time

otp =random.randint(1000,9000)
expire_time = 10

print("your opt is :",otp)
start_time =time.time()

user_otp =input("enter your otp in 10 sec :")
while user_otp =="":
    print("You didn't type otp retry!")
    user_otp =input("enter your otp in 10 sec :")

end_time =time.time()


if end_time - start_time > expire_time:
    print("otp is expire")
    
elif user_otp == str(otp):
    print("opt is Verified successfully")

else:
    print("invalid otp")    