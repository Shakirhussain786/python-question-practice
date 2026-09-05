import random
print("Password Generator")
print("1.Create Your Own Password ")
print("2.Ganerate random Password ")
option =int(input("Choose one option :")) 
char = 'abcdefghijklmnopqrstuvwxyz@#$&+?0!123456789'

if option == 2:
    Password = "Your Password : "
    for i in range(10):
        Password += random.choice(char)
    print(Password)    
    
elif option == 1:
    p =input("Create your password :")
    while len(p) <= 10:
        print("password length must be 10 digits")
        p =input("Create your password :")
    print("password Create Successfully")
    print(f"Your Password is : {p}")    
else:
    print("wrong choose!")   