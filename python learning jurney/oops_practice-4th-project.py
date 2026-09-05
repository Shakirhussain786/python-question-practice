class product:
    def __init__(self,name,price):
        self.name = name
        self.price = price

class ShoppingCard:
    def __init__(self):
        self.card = []
        
    def add_product(self,product):
        self.card.append(product)
        print(product.name,"added to card")
        
    def showcard(self):
        if len(self.card) == 0:
            print("card is empty...!")
        else:
            print("items in card") 
            for item in self.card:
                print(item.name,"-",item.price)
                
    def total_bill(self):
        
        total = 0
        for item in self.card:
            total += item.price
            print("Total bill: ",total)
        if total == 0:
            print("Not in list...")   
        else:
            pass    
            
p1 = product("Mobile", 50000) 
p2 = product("Pc",80000)
p3 = product("Cake",6000)

card = ShoppingCard()

while True:
    print("---Shop---")
    print("1.veiw_product")
    print("2.add Mobile")
    print("3.add pc ")
    print("4.add Cake")
    print("5.total_bill")
    print("6.Exit")
    
    option = int(input("Choose One option: ")) 
    
    if option == 1:
        print("Mobile -",50000) 
        print("Pc -",80000)
        print("Cake -",6000)
        
    elif option == 2:
        card.add_product(p1)
    elif option == 3:
        card.add_product(p2)
    elif option == 4:
        card.add_product(p3)
    elif option == 5:
        card.total_bill()
    elif option == 6:
        print("Thanks for shopping...")
        break
    else:
        print("Invalid option...!")             