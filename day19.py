print("===== PERSONAL EXPENSE TRACKER =====")
expenses = []
def add_expense():
    category = input("Enter expense category: ")
    amount = float(input("Enter expense amount: "))
    if amount <= 0:
        print("Please enter a valid amount.")
        return
    expense = {
        "category": category,
        "amount": amount
    }
    expenses.append(expense)
    print("Expense added successfully!")
def view_expenses():
    if not expenses:
        print("No expenses recorded yet.")
        return
    print("\n===== EXPENSE HISTORY =====")
    for i, expense in enumerate(expenses, start=1):
        print(i, expense["category"], "-", expense["amount"])
def show_total():
    total = sum(expense["amount"] for expense in expenses)
    print("Total Expenses: Rs.", round(total, 2))
while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total")
    print("4. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        show_total()
    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break
    else:
        print("Invalid choice! Try again.")
