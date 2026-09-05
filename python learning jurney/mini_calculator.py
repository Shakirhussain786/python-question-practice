Cal = (" ***_Calculator_*** \n")
print(f"{Cal}1.add\n2.Multiply\n3.Divide\n4.Substract") 
ask =input("Choose One Option :")

while ask == "":
    print("You don't Choose any option")
    ask =input("Choose One Option :")

def add(a,b):
    print("Adding")
    print("the sum is : ",a+b)
    
def Multi(a,b):
    print("Multiplying")
    print("total is : ",a*b)

def Divide(a,b):
    print("Dividing")
    print("the division is : ",a/b)

 
def Substract(a,b):
    print("Substracting")
    print("the subtract is : ",a-b)

if ask == "1":
    a =int(input("enter your 1st  Num: ")) 
    b =int(input("enter your 2nd Num: ")) 
    add(a,b)
    
if ask == "2":
    a =int(input("enter your 1st  Num: ")) 
    b =int(input("enter your 2nd Num: ")) 
    Multi(a,b)    
    
if ask == "3":
    a =int(input("enter your 1st  Num: ")) 
    b =int(input("enter your 2nd Num: ")) 
    Divide(a,b)    
    
if ask == "4":
    a =int(input("enter your 1st  Num: ")) 
    b =int(input("enter your 2nd Num: ")) 
    Substract(a,b)    