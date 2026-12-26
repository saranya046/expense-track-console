import json
def save_data():
    with open("expenses.json", "w") as f:
        json.dump(expenses, f)
def load_data():
    global expenses
    try:
        with open("expenses.json", "r") as f:
            expenses = json.load(f)
    except FileNotFoundError:
        expenses = []

def add_expense(title, amount, category):
    expense = {"Title":title,"Amount":amount ,"Category" :category}
    expenses.append(expense)

# expense total
def get_total():
    total = 0
    for expense in expenses:
        total+=expense["Amount"]
    return total

#category wise total
def get_category_total(category):
    cat_total = 0 
    for expense in expenses:
        if expense["Category"] == category:
            cat_total+=expense["Amount"]
    return cat_total

#delete expense
def delete_expense(title):
    for expense in expenses:
        if expense["Title"] == title:
            expenses.remove(expense)
            break 

#edit expense
def update_amount(title, new_amount):
    for expense in expenses:
        if expense["Title"] ==title:
            expense["Amount"] = new_amount
            break

#user input
def show_menu():
    print("\n1. Add expense")
    print("2. Show all expenses")
    print("3. Show total")
    print("4. Category total")
    print("5. Delete expense")
    print("6. Update amount")
    print("7. Exit")
    
load_data()
while True:
    show_menu()
    choice = input("Enter choice: ")
    if choice == "1":
        title = input("Enter the title:")
        try:
            amount = int(input("Enter the amount:"))
        except ValueError:
            print("Number mattum type pannunga")
            continue
        category = input("Enter the category of expense:")
        add_expense(title, amount, category)
        save_data()
    elif choice == "2":
        if not expenses:
            print("Expenses athum illa...")
        else:
            for expense in expenses:
                print(expense["Title"],"->",expense["Amount"] ,"->",expense["Category"])
    elif choice == "3":
        print("Total expense :",get_total())
    elif choice == "4":
        category = input("Enter the Category:")
        print(category,"total :",get_category_total(category))
    elif choice == "5":
        title = input("Enter the expense to be deleted:")
        delete_expense(title)
        print("Deleted ...")
        save_data()
    elif choice == "6":
        title = input("Enter the title to change the amount:")
        try:
            amount = int(input("Enter the amount:"))
        except ValueError:
            print("Amount should be in number")
            continue
        update_amount(title,amount)
        print("Updated...")
        save_data()
    elif choice =="7":
        break