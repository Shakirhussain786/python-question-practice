Cal = (" ***_Calculator_*** \n")
print(f"{Cal}1.add\n2.Multiply\n3.Divide\n4.Subtract") 
ask =input("Choose One Option :")

while ask == "":
    print("You didn't Choose any option!")
    ask =input("Choose One Option :")


if ask == "1":
    print("Adding ➕")
    a =int(input("enter your 1st Num :")) 
    b =int(input("enter your 2nd Num :")) 
    Sum = a+b
    print(f"the total sum is :{Sum}") 
    
if ask == "2":
    print("Multiplying ✖️")
    a =int(input("enter your 1st Num :")) 
    b =int(input("enter your 2nd Num :")) 
    Sum = a*b
    print(f"the total sum is :{Sum}") 
    
if ask == "3":
    print("Dividing ➗")
    a =int(input("enter your 1st Num :")) 
    b =int(input("enter your 2nd Num :")) 
    Sum = a/b
    print(f"the total sum is :{Sum}") 
    
if ask == "4":
    print("Subtracting ➖")
    a =int(input("enter your 1st Num :")) 
    b =int(input("enter your 2nd Num :")) 
    Sum = a-b
    print(f"the total sum is :{Sum}")      
    
else:
    print("Not in option")
    
#Simple Calculater +-*/   