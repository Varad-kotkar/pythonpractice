# added delete and update features 
choice=0
expenses=[]
while choice!=5:
    print("add expense: 1")
    print("view expense: 2")
    print("Delete expense: 3")
    print("Update expense: 4")
    print("Exit: 5")
    choice=int(input("Enter choice: "))

    if choice ==1:
        # id = int(input("Enter Id: "))
        id_exists = True
        # for expense in expenses:
        #     if expense["id"]==id:
        #         id_exists = True
        # if id_exists == True:
        #     print("ID alreay exist")
        # else:
        #     print("Valid ID")
        while id_exists:
            id = int(input("Enter Id: "))
            id_exists=False
            for expense in expenses:
                if expense["id"] == id:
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

        expenses.append({"id":id,"amount":amt,"product":product,"category":category})
    elif choice ==2:
        for expense in expenses:
            print("id: ",expense["id"])
            print("amount: ",expense["amount"])
            print("product: ",expense["product"])
            print("category: ",expense["category"])
    elif choice == 3:
        get_id=int(input("enter id to delete"))
        for expense in expenses:
            if expense["id"]==get_id:
                expenses.remove(expense)
                break
        else:
            print("Expense not found!")
    elif choice == 4:
        update_id=int(input("enter id of expense to update "))
        # new_amt=int(input("Enter Amount : "))
        # while new_amt <= 0:
        #     print("Invalid amount")
        #     new_amt=int(input("Enter Amount : "))
        # else:
        #     print("Valid amount")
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
    elif choice == 5:
        print("Goodbye!")
    else:
        print("Invalid Number")
