

# Personal Expense Tracker
# A command-line application for recording and managing expenses.
import json
import math

import os
def validate_expenses(expenses):
    """Check whether the recorded expenses contain valid data"""
    if not isinstance(expenses,dict):
        return False
    for key,value in expenses.items():
        if not isinstance(key,str) or not key.strip():
            return False
        if not isinstance(value,(int,float)):
            return False
        if isinstance(value, bool):
         return False
         try:
           if value < 0 or not math.isfinite(value):
            return False
         except OverflowError:
           return False
    return True


def load_expenses():
    """Retrieve recorded expenses from the saved JSON file"""
    try:
        with open("expenses.json","r") as file:
            expenses = json.load(file)
            is_valid =validate_expenses(expenses)
            if is_valid:
                return expenses
            else:
                print("Invalid expense data.")
                raise SystemExit(1)
           
    except FileNotFoundError:
             # First-time users start with an empty dictionary.
            return {}
    except json.JSONDecodeError:
           # Prevent accidental overwriting of damaged data.
           print("An error has occured")
           raise SystemExit(1)
        


  
def display_menu():
    """Display the available expense management options."""
    print("\n===== PERSONAL EXPENSE TRACKER =====")
    print("1. Add expense")
    print("2. View expenses")
    print("3. Calculate total expenses")
    print("4. Save expenses")
    print("5. Exit")


def add_expense(expenses):
    """Record an expense and update its category total."""

    # Standardise category names to prevent duplicate categories.
    category = input("Enter an expense category: ").strip().title()

    if not category:
        print("Category cannot be empty.")
        return False

    try:
        amount = float(input("Enter an expense amount: R"))

        if amount >= 0 and math.isfinite(amount):
            # Accumulate expenses under the same category.
            new_total = expenses.get(category, 0) + amount

            if math.isfinite(new_total):
                expenses[category] = new_total
                print("Expense added successfully!")
                return True

            else:
                print("Category total is too large.")
                return False

        else:
            print("Please enter a finite, non-negative amount.")
            return False

    except ValueError:
        print("Please enter a numerical value.")
        return False


def view_expenses(expenses):
    """Display all recorded expense categories and amounts."""

    if not expenses:
        print("There are no recorded expenses.")
        return

    print("\n===== RECORDED EXPENSES =====")

    for category, amount in expenses.items():
        print(f"{category}: R{amount:.2f}")


def calculate_total(expenses):
    """Return the total amount of all recorded expenses."""

    try:
        total = sum(expenses.values())

        if math.isfinite(total):
            return total

        return None

    except OverflowError:
        return None
def save_expenses(expenses):
    """Save the recorded expenses safely to a JSON file."""

    try:
        with open("expenses.tmp", "w") as file:
            json.dump(expenses, file, indent=4)

        os.replace("expenses.tmp", "expenses.json")

        print("Your expenses were saved successfully!")
        return True

    except OSError as error:
        print(f"Unable to save file: {error}")
        return False

          


def main():
    expenses = load_expenses()
    unsaved_changes = False

    # Run the interactive menu until the user chooses to exit.
    while True:
        display_menu()
        option = input("Enter your choice: ").strip()

        if option == "1":
            if add_expense(expenses):
                unsaved_changes = True

        elif option == "2":
            view_expenses(expenses)

        elif option == "3":
            total = calculate_total(expenses)
            if total is not None:
             print("\n===== TOTAL EXPENSES =====")
             print(f"Total spending: R{total:.2f}")
            else:
                print("Unable to calculate total: amount is too large.")

        elif option == "4":
            if save_expenses(expenses):
                unsaved_changes = False

        elif option == "5":
            if unsaved_changes:
                answer = input(
                    "Do you want to save before exiting? (yes/no): "
                ).strip().lower()

                if answer == "yes":
                    if not save_expenses(expenses):
                        continue

                    unsaved_changes = False

                elif answer != "no":
                    print("Invalid response.")
                    continue

            print("Thank you for using the Expense Tracker. Goodbye!")
            break

        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
  main()   
    
              
          


