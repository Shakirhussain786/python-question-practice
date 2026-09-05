class Notebook:
    def __init__(self):
        self.items = []
        
    def View_items(self):
        print(f"Your item is {self.items}") 
        
    def Remove_items(self):
        item = input("Enter item name: ").lower()
        if item in self.items:
            self.items.remove(item)
            print(f"{item} has been removed...")
        else:
            print(f"{item} not is list")
            
    def Add_items(self):
        item = input("Enter item name: ").lower()
        if item in self.items:
            print(f"{item} is already available is list ")
        else:
            self.items.append(item)
            print(f"{item} add successfully...")
            
    def Check_items(self):
        item = input("Enter name of item: ").lower()
        if item in self.items:
            print("Available")
        else:
            print(f"{item} is not in list")   
            
    def Reset_items(self):
        ask = input("Do you want to reset your data (y/n)").lower()
        if ask == "y":
            self.items.clear()
            print("Rest successfully...")
        elif ask == "n":
            print("ok...")
        else:
            print("invalid option")
            
n1 = Notebook()
Open = True
while Open == True:
     print("---NoteBook---")   
     print("1.View_items")     
     print("2.Remove_items")  
     print("3.Add_items")
     print("4.Check_items")
     print("5.Reset_items")
     print("6.Exit")
     
     option = int(input("Choice Any option:")) 
     if option == 1:
         n1.View_items()
     elif option == 2:
         n1.Remove_items() 
     elif option == 3:
         n1.Add_items() 
     elif option == 4:
         n1.Check_items() 
     elif option == 5:
         n1.Reset_items() 
     elif option == 6:
         print("Program are closed...")   
         Open = False
         break
         