from storage import save_expenses, load_expenses
from expenses import (
    add_expense,
    view_expenses,
    delete_expense,
    update_expense
)
expenses = load_expenses()


def select_function():

    while True:
        
        print("add expense: 1")
        print("view expense: 2")
        print("Delete expense: 3")
        print("Update expense: 4")
        print("Exit: 5")
        try:
            choice=int(input("Enter choice: "))
        except ValueError:
            print("Invalid choice! Enter a number.")
            continue
        if choice==1:
           add_expense(expenses)
           save_expenses(expenses)
        elif choice==2:
            view_expenses(expenses)
        elif choice==3:
            delete_expense(expenses)
            save_expenses(expenses)
        elif choice==4:
            update_expense(expenses)
            save_expenses(expenses)
        elif choice==5:
            print("Goodbye")
            break
        else:
            print("invalid choice ")


# select_function()
if __name__ == "__main__":
    select_function()