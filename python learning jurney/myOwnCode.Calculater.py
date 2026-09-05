Cal = (" ***_Calculator_*** \n")
print(f"{Cal}1.add\n2.Multiply\n3.Divide\n4.Substract") 
ask =input("Choose One Option :")

while ask == "":
    print("You don't Choose any option")
    ask =input("Choose One Option :")

def add():
    print("Adding")
    a =int(input("enter your 1st  Num: ")) 
    b =int(input("enter your 2nd Num: "))
    C = a+b
    return C
    
def Multi():
    print("Multiplying")
    a =int(input("enter your 1st  Num: ")) 
    b =int(input("enter your 2nd Num: "))
    C = a*b
    return C

def Divide():
    print("Dividing")
    a =int(input("enter your 1st  Num: ")) 
    b =int(input("enter your 2nd Num: "))
    C = a / b
    return C

 
def Substract():
    print("Substracting")
    a =int(input("enter your 1st  Num: ")) 
    b =int(input("enter your 2nd Num: "))
    C = a-b
    return C


result_Add = add()
print(result_Add)

result_M =Multi()   
print(result_M)

result_D = Divide()   
print(result_D)

result_S = Substract()   
print(result_S)
            

