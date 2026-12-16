# Expense Tracker - Installment 6: every job a function
# Author: Luiz Mandy R. Moldes
# Menu tracker where every job lives in its own function


def print_banner():
    """Print the banner at the start."""
    print("=" * 40)
    print("\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)


def print_menu():
    """Print the main menu."""
    print("\nMAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit")


def print_footer(name):
    """Print the footer with the author name."""
    print("-" * 40)
    print(f"Made by: {name}  |  Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax for a subtotal."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return the size message for an amount."""
    if amount > 200:
        return "  Huge expense - are you sure?"
    elif amount > 100:
        return "  Big expense."
    elif amount > 50:
        return "  Moderate expense."
    else:
        return "  Small expense."


def add_expense(expenses):
    """Ask for one expense and add it to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expense = {"item": item, "amount": amount, "category": category}
    expenses.append(expense)
    print(size_message(amount))


def show_expenses(expenses):
    """Print every expense, numbered."""
    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        number = 1
        for expense in expenses:
            print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']}")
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
    print(f"\tExpenses:\t\t{count}")
    print(f"\tSubtotal:\t\t${subtotal}")
    print(f"\tTax ({tax_percent}%):\t\t${tax}")
    print(f"\tGrand total:\t\t${total}")
    if over_budget:
        print(f"\tOver budget by ${total - budget}!")
    elif total > budget * 0.9:
        print(f"\tCareful: only ${left} left.")
    else:
        print(f"\tWithin budget. ${left} left.")


def main():
    """Run the whole tracker."""
    expenses = []
    print_banner()

    # setup questions, asked only once
    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

    choice = ""
    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ")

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

    print_footer("Luiz Mandy R. Moldes")


main()