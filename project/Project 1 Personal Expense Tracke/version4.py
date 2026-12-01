import json
try :
    with open("expenses.json","r") as file:
        expenses=json.load(file)
except FileNotFoundError:
    expenses=[]
    # with open("expenses.json","w") as file:
    #     json.dump(expenses,file)
except json.JSONDecodeError:
    expenses=[]

def save_expenses(expenses):
    with open("expenses.json","w") as file:
        json.dump(expenses,file)

def add_expense(expenses):
        id_exists = True
        while id_exists:
            try :
                expense_id = int(input("Enter Id: "))
            except ValueError:
                print("invalid input")
                continue
            id_exists=False
            for expense in expenses:
                if expense["id"] == expense_id :
                    id_exists = True
                    print("ID already exists")
        while True:
            try:    
                amt=int(input("Enter Amount : "))
            except ValueError:
                print("invalid input")
                continue
            if amt <= 0:
                print("Amount must be positive")
                continue
            
            break 

        # while amt <= 0:
        #     print("Invalid amount")
        #     amt=int(input("Enter Amount : "))
        # else:
        #     print("Valid amount")
        product=input("Enter the Product Name: ")
        category= input("Enter the Category : ")

        expenses.append({"id":expense_id ,"amount":amt,"product":product,"category":category})

def view_expenses(expenses):
     for expense in expenses:
        print("id: ",expense["id"])
        print("amount: ",expense["amount"])
        print("product: ",expense["product"])
        print("category: ",expense["category"])

def delete_expense(expenses):
    while True:
        try:    
            get_id=int(input("enter id to delete"))

        except ValueError:
            print("invalid input")
            continue
        break
    # get_id=int(input("enter id to delete"))
    for expense in expenses:
        if expense["id"]==get_id:
            expenses.remove(expense)
            break
    else:
        print("Expense not found!")

def update_expense(expenses):
    while True:
        try:    
            update_id=int(input("enter id of expense to update "))
        except ValueError:
            print("invalid input")
            continue
        break
    # update_id=int(input("enter id of expense to update "))
    for expense in expenses:
        if expense["id"]==update_id:
            while True:
                try:    
                    new_amt=int(input("Enter Amount : "))
                except ValueError:
                    print("invalid input")
                    continue
                
            # new_amt=int(input("Enter Amount : "))
                if new_amt <= 0:
                    print("Invalid amount")
                    continue
                break
            else:
                print("Valid amount")
            expense["amount"]=new_amt
            break
    else:
        print("Expense not found!")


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


select_function()