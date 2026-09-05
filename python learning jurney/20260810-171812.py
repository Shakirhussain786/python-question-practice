import csv

expenses = []


def load():
    try:
        with open("expenses.csv", "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                expense = {
                    "date": row["date"],
                    "category": row["category"],
                    "amount": int(row["amount"]),
                    "note": row["note"]
                }

                expenses.append(expense)

    except FileNotFoundError:
        pass


def save():
    with open("expenses.csv", "w", newline="") as file:

        fields = ["date", "category", "amount", "note"]

        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()

        for expense in expenses:
            writer.writerow(expense)

    print("Expenses saved successfully.\n")


def add_expense():

    date = input("Enter Date (DD-MM): ")
    category = input("Enter Category: ")
    amount = int(input("Enter Amount: "))
    note = input("Enter Note: ")

    expense = {
        "date": date,
        "category": category,
        "amount": amount,
        "note": note
    }

    expenses.append(expense)

    print("Expense added successfully.\n")


def show_all():

    if len(expenses) == 0:
        print("No expenses found.\n")
        return

    print("\n------ All Expenses ------")

    for expense in expenses:
        print(
            expense["date"],
            "|",
            expense["category"],
            "| Rs.",
            expense["amount"],
            "|",
            expense["note"]
        )

    print()


def report():

    if len(expenses) == 0:
        print("No expenses available.\n")
        return

    amounts = [expense["amount"] for expense in expenses]

    total = sum(amounts)

    average = total / len(amounts)

    categories = {}

    for expense in expenses:

        category = expense["category"]

        if category in categories:
            categories[category] += expense["amount"]
        else:
            categories[category] = expense["amount"]

    top_category = max(categories, key=categories.get)

    print("\n------ Report ------")
    print("Total Spent :", total)
    print("Average :", round(average, 2))
    print("Top Category :", top_category)
    print()


load()

while True:

    print("===== My Money Manager =====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Report")
    print("4. Save")
    print("5. Quit")

    choice = input("Choose: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        show_all()

    elif choice == "3":
        report()

    elif choice == "4":
        save()

    elif choice == "5":
        save()
        print("Good Bye!")
        break

    else:
        print("Invalid Choice.\n")