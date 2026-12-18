# Expense Tracker - Installment 7: Remembers and Never Crashes
# Author: Mirexelle Vincent C. Piol
# Same tracker as Installment 6, now it saves to expenses.csv and never crashes.


def print_banner():
    """Print the landing banner."""
    print("=" * 40)
    print("\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)
    print()


def print_menu():
    """Print the main menu."""
    print()
    print("MAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit")


def print_footer(name):
    """Print the closing lines."""
    print("-" * 40)
    print("Made by: Mirexelle Vincent C. Piol  |  Installment 7")
    print("=" * 40)


def ask_number(prompt):
    """Ask until the user types a number, then return it as a float."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def calculate_tax(subtotal, tax_percent):
    """Return the tax for a subtotal."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return the size message for an amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def load_expenses():
    """Load saved expenses from expenses.csv and return the list."""
    expenses = []
    try:
        file = open("expenses.csv", "r")
        for line in file:
            parts = line.strip().split(",")
            if line.strip() == "":
                continue
            expenses.append({"item": parts[0], "amount": float(parts[1]), "category": parts[2]})
        file.close()
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses


def save_expenses(expenses):
    """Rewrite expenses.csv with every expense in the list."""
    file = open("expenses.csv", "w")
    for expense in expenses:
        file.write(f"{expense['item']},{expense['amount']},{expense['category']}\n")
    file.close()


def add_expense(expenses):
    """Ask for one expense, add it to the list and save the list."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()
    expenses.append({"item": item, "amount": amount, "category": category})
    print(f"  {size_message(amount)}")
    save_expenses(expenses)


def show_expenses(expenses):
    """Print every expense, numbered."""
    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        number = 1
        for expense in expenses:
            print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']:.2f}")
            number += 1


def show_total(expenses, tax_percent, budget):
    """Print the count, totals and the budget verdict."""
    count = len(expenses)
    subtotal = 0
    for expense in expenses:
        subtotal += expense["amount"]
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    over_budget = total > budget
    left = budget - total
    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal:.2f}")
    print(f"  Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"  Grand total:\t${total:.2f}")
    if over_budget:
        print(f"  Over budget by ${total - budget:.2f}!")
    elif total > budget * 0.9:
        print(f"  Careful: only ${left:.2f} left.")
    else:
        print(f"  Within budget. ${left:.2f} left.")


def main():
    """Run the whole tracker."""
    print_banner()
    expenses = load_expenses()
    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")
    choice = ""
    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print(f"Goodbye, {name}!")
        else:
            print("  Please choose 1, 2, 3 or 4.")
    print_footer(name)


main()