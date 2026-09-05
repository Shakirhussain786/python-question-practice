#Currency_Converter
Project_name = ("***_CURRENCY Converter_***")
List =(f"{Project_name}\n Name Of Currency\n1.Usdt to Pkr\n2.Inr to pkr\n3.Bitcoin to Usdt\n4.Price of all Currency")
print(List)

User =input("Choose Any Option: ")

while User == "":
    print("You didn't Choose any option")
    User =input("Choose Any Option: ")
    
def Usdt_to_Pkr():
    print("\n*_Usdt to Pkr_*")
    a =int(input("enter Usdt amount :")) 
    b =280
    sum =a*b
    print(f"{a} Usdt = {sum} Pkr")
    print("You Choose option",User)

def Inr_to_pkr():
    print("\n*_Inr to Pkr_*")
    a =int(input("enter Inr amount :")) 
    b = 3
    sum = a*b
    print(f"{a} Inr = {sum} Pkr")
    print("You Choose option",User)
 
def Bitcoin_to_Usdt():
    print("\n*_Bitcoin to Usdt_*")
    a =int(input("enter Bitcoin amount :")) 
    b = 80000
    sum = a*b
    print(f"{a} Bitcoin = {sum} Usdt")  
    print("You Choose option",User) 
    
def Price_all():
    B =("1 Bitcoin = 80000 Usdt")
    I =("1 Inr = 3 Pkr")
    U =("1 Usdt = 280 Pkr")
    print(f"\nPrice of all Currency\n{B}\n{I}\n{U}")
    print("You Choose option",User)
    

if User == "1":
    Usdt_to_Pkr()    
    
if User == "2":
    Inr_to_pkr()
    
if User == "3":
    Bitcoin_to_Usdt()
    
if User == "4":
    Price_all()