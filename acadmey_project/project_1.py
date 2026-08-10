
expenses = []
count = 0
def add_Expenses():

    global count
    global expenses

    print("You choose option 1:")
    print("Now we are adding...")

    amount = input("Enter amount:")
    catogery = input("Enter catogery name:")
    name = input("Enter name of item:")
    date = input("Enter date (dd-mm-yy):")

    data = {
        "amount" : amount,
        "catogery" : catogery,
        "name" : name,
        "date" : date
    }

    expenses.append(data)
    count += 1
    print("added successfully...")
    

def save():
    
    for d in expenses:
            with open("data.csv" , "w") as wr:
                wr.write(d["amount"]+ ","+d["catogery"]+ ","+d["name"]+ ","+d["date"]+ "\n")
                print("Your file saved successfully...")

 

def show():

    if len(expenses) == 0:
        print("Your list is currently Empty...!")
    else:
        print("----Your tasks----")
        for expense in expenses:
            print(expenses["amount"])

def report():

    if len(expenses) == 0:
        print("Your Report is currently Empty...!")

    amounts = [exp["amount"] for exp in expenses]
    

    total_expenses = sum(amounts)
    most_expsensive_item = ""
    
    order = {}
    for exp in expenses:
        order = expenses["amount"]
        if ord in order:
            order["amount"] += expenses["amount"]
                
    
    print("\n-----Your Report-----")
    print("Total items = ",count)
    print("Total Expense = ",total_expenses)
    print("Most Expensive item you buyed = ",most_expsensive_item)


while True:
    print("\n===MONEY MANAGEMENT SYSTEM===")
    print("1.Add Expense ")
    print("2.Save ")
    print("3.Report ")
    print("4.View All Expenses ")
    print("5.Exit\n")

    option = int(input("choose any option:"))

    if option == 1:
        add_Expenses()
    elif option == 2:
        save()
    elif option == 3:
        report()
    elif option == 4:
        show()
    elif option == 5:
        print("You choose Exit...!")
        print("Now program are closed...")#
        break

    else:
        print("invalid choose... please choose between(1-5):")