'''
info = ("Collecting Data from User") 
Phone = input("enter your phone number :")

while len(Phone) != 11:
    print("Phone number must be 11 digits!")
    Phone =input("kindly,,enter your phone number :")
    
Password =input("Enter a strong password ") 
while len(Password) != 8:
    print("Password length Must be 8 Character")
    Password =input("kindly,Enter a strong password ") 
    
Name =input("Enter Your name :") 
while Name == "":
    print("You don't type anything!")
    Name =input("kindly,Enter your name :") 
  
Age =int(input("Enter Your age :"))   
while Age >= 100:
    print("Human age error")
    Age =int(input("kindly,Enter your real age :")) 
print("\n",info)
print(f"Your phone num is :{Phone}\nYour Password is :{Password}\nYour Age is :{Age}\n")
print("Thanks You")
'''
import random
random = randint("Head")