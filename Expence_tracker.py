#                       Expence Tracker


name = input("Enter your name: ")
project_name = "Expence Calculator"

print("Hello",name,"Welcome to",project_name.title())

expenses = []   # storing expences


def add_expense():
    name = input("Expense name: ")
    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("Invalid amount. Expense not added.")
        return
    expenses.append({"name": name, "amount": amount})
    print("Expense added!")


def show_expenses():
    if len(expenses) == 0:
        print("No expenses yet.")
        return
    print("\nYour Expenses")
    number = 1
    for item in expenses:
        print(f"{number}. {item['name']} - {item['amount']}")
        number += 1


def show_total():
    total = 0
    for item in expenses:
        total += item["amount"]
    print(f"Total spent: {total}")


def delete_expense():
    show_expenses()
    if len(expenses) == 0:
        return
    try:
        number = int(input("Enter number to delete: "))
        expenses.pop(number - 1)
        print("Expense deleted!")
    except (ValueError):
        print("Invalid number.")


# asking for queries
while True:
    print("\n EXPENSE TRACKER")
    print("1. Add expense")
    print("2. Show expenses")
    print("3. Show total")
    print("4. Delete expense")
    print("5. Exit")
    choice = input("Choose (1-5): ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        show_expenses()
    elif choice == "3":
        show_total()
    elif choice == "4":
        delete_expense()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")


# Asking if want to calculate again or not
    again = input("\nDo you want to calculate again? (yes/no): ").lower()
    if again != "yes":
        print("Goodbye!")
        break