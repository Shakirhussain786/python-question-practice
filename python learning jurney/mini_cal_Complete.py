Cal = (" ***_Calculator_*** \n")
print(f"{Cal}1.add\n2.Multiply\n3.Divide\n4.Substract") 
ask =input("Choose One Option :")

while ask == "":
    print("You don't Choose any option")
    ask =input("Choose One Option :")

def add(a,b):
    print("Adding")
    a =int(input("enter your 1st  Num: ")) 
    b =int(input("enter your 2nd Num: ")) 
    print("the sum is : ",a+b)
    
def Multi(a,b):
    print("Multiplying")
    a =int(input("enter your 1st  Num: ")) 
    b =int(input("enter your 2nd Num: "))
    print("total is : ",a*b)

def Divide(a,b):
    print("Dividing")
    a =int(input("enter your 1st  Num: ")) 
    b =int(input("enter your 2nd Num: "))
    print("the division is : ",a/b)

 
def Substract(a,b):
    print("Substracting")
    a =int(input("enter your 1st  Num: ")) 
    b =int(input("enter your 2nd Num: "))
    print("the subtract is : ",a-b)

if ask == "1":
    add("a","b")
if ask == "2":
    Multi("a","b")    
    
if ask == "3":
    Divide("a","b")    
    
if ask == "4":
    Substract("a","b")    