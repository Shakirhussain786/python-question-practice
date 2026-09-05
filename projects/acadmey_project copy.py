#Money Management System

expenses = []
count = 0


def add_Expenses(): # for add

    global count
    

    print("You choose option 1:")
    

    amount = int(input("Enter amount: "))
    catogery = input("Enter catogery name: ").lower()
    name = input("Enter name of item: ").lower()
    date = input("Enter date (dd-mm-yy): ")

    data = {
        "amount": amount,
        "catogery": catogery,
        "name": name,
        "date": date
    }

    expenses.append(data)
    count += 1

    print("\nAdded successfully...")


def save(): #for save

    if len(expenses) == 0:
        print("There are no expenses to save!")
        return

    with open("data.csv", "w") as wr:

        for d in expenses:
            wr.write(
                str(d["amount"]) + "," +
                d["catogery"] + "," +
                d["name"] + "," +
                d["date"] + "\n"
            )

    print("Your file saved successfully...")


def show(): #for show items

    if len(expenses) == 0:
        print("Your list is currently Empty...!")
    else:
        print("\n----Your Expenses----")

        for expense in expenses:
            print(
                "Amount:", expense["amount"],
                "| Category:", expense["catogery"],
                "| Item:", expense["name"],
                "| Date:", expense["date"]
            )


def report(): #for show your activity

    if len(expenses) == 0:
        print("Your Report is currently Empty...!")
        return

    amounts = [exp["amount"] for exp in expenses]

    total_expenses = sum(amounts)

    # Find most expensive item
    most_expensive_item = expenses[0]

    for exp in expenses:
        if exp["amount"] > most_expensive_item["amount"]:
            most_expensive_item = exp

    print("\n-----Your Report-----")
    print("Total items =", count)
    print("Total Expense =", total_expenses)

    print(
        "Most Expensive item you bought (",
        most_expensive_item["name"],
        "=", most_expensive_item["amount"],")"
    )

#main window
while True:

    print("\n=== MONEY MANAGEMENT SYSTEM ===")
    print("1. Add Expense")
    print("2. Save")
    print("3. Report")
    print("4. View All Expenses")
    print("5. Exit\n")

    option = int(input("Choose any option: "))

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
        print("Now program is closed...")
        break
    else:
        print("Invalid choice... Please choose between (1-5)")

                            #CodeWthShakir
