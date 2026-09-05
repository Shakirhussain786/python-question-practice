#Calculater

    #for addition
def for_add(num1, num2):
    add = num1 + num2
    print(f"Sum = {add}")
    #for subtract
def for_subtract(num1, num2):
    subtract = num1- num2
    print(f"Subtract = {subtract}")
    #for multiply
def for_Multiply(num1, num2):
    multiply = num1 * num2
    print(f"Multiply = {multiply}")
    #for division
def for_division(num1, num2):
    division = num1 / num2
    print(f"Divide = {division}")
    
    
#mainwindow
print("\t-----Calculater-----")
print("\t    1    2   3   +")
print("\t    4    5   6   -")
print("\t    7    8   9   ×")
print("\t         0       ÷")
print("\t--------------------")
print("For close program type (786)")#secrete code for close program
#loop
while True:
    try:
        num1 = int(input("Enter a number:")) 
        if num1 == 786:
            off = input("do you want to close?(y/n)").lower()
            if off == "y":
                print("program Closed")
                break
            else:
                pass
        symbol = input("enter symbol (+,×,÷,-):").lower()
        if symbol != ("+" or "-" or "÷" or "×"):
            print("symbol error!")
            continue
        num2 = int(input("Enter Second number:")) 
        #Conditions for(+,-,÷,×)
        if symbol == "+":
            for_add(num1,num2)
        elif symbol == "-":
            for_subtract(num1,num2)
        elif symbol == "×":
            for_Multiply(num1,num2)
        elif symbol == "÷":
            for_division(num1,num2)
        
    except ValueError:
        print("type only num! ")    
    except ZeroDivisionError:
        print("can't divide with zero")
    
                         #CodeWithShakir