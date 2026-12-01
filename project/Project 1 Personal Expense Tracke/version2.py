def add_expense(expenses):
        id_exists = True
        while id_exists:
            expense_id = int(input("Enter Id: "))
            id_exists=False
            for expense in expenses:
                if expense["id"] == expense_id :
                    id_exists = True
                    print("ID already exists")
            
        amt=int(input("Enter Amount : "))
        while amt <= 0:
            print("Invalid amount")
            amt=int(input("Enter Amount : "))
        else:
            print("Valid amount")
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
    get_id=int(input("enter id to delete"))
    for expense in expenses:
        if expense["id"]==get_id:
            expenses.remove(expense)
            break
    else:
        print("Expense not found!")

def update_expense(expenses):
    update_id=int(input("enter id of expense to update "))
    for expense in expenses:
        if expense["id"]==update_id:
            new_amt=int(input("Enter Amount : "))
            while new_amt <= 0:
                print("Invalid amount")
                new_amt=int(input("Enter Amount : "))
            else:
                print("Valid amount")
            expense["amount"]=new_amt
            break
    else:
        print("Expense not found!")


def select_function():
    # print("add expense: 1")
    # print("view expense: 2")
    # print("Delete expense: 3")
    # print("Update expense: 4")
    # print("Exit: 5")
    # choice=int(input("Enter choice: "))
    # # expenses=[]
    # while choice!=5:
    while True:
        
        print("add expense: 1")
        print("view expense: 2")
        print("Delete expense: 3")
        print("Update expense: 4")
        print("Exit: 5")
        choice=int(input("Enter choice: "))
        if choice==1:
           add_expense(expenses)
        elif choice==2:
            view_expenses(expenses)
        elif choice==3:
            delete_expense(expenses)
        elif choice==4:
            update_expense(expenses)
        elif choice==5:
            print("Goodbye")
            break
        else:
            print("invalid choice ")


expenses=[]
# print(select_function())
select_function()