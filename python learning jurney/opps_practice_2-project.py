class library:
    def __init__(self):
        self.books = []
    
    def add_book(self,book):
        self.books.append(book)
        print("book added...")
    
    def remove_book(self,book):
        if book in self.books:
            self.books.remove(book)
            print("Removed...")
    
    def show_book(self):
        if len(self.books) == 0:
            print("Not available")
        else:
            print("Available")    
            for book in self.books:
                print("-",book)
library = library()             
while True:
    print("____Library_____")   
    print("1.Add_Book")
    print("2.Remove_book")
    print("3.Show_book")
    print("4.Exit Program")
    
    option =int(input("choose One option: "))
    
    if option == 1:
        book =input("Enter book name: ").lower()
        library.add_book(book)
     
    elif option == 2:
        book =input("enter book name: ").lower()
        library.remove_book(book)
        
    elif option == 3:
        library.show_book()
        
    elif option == 4:
        print("Bye...")   
        break
    else:
        print("invalid option")    