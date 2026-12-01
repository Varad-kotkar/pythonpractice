choice=0
expenses=[]
while choice!=3:
    print("add expense: 1")
    print("view expense: 2")
    print("Exit: 3")
    choice=int(input("Enter choice: "))

    if choice ==1:
        id = int(input("Enter Id: "))
        amt=int(input("Enter Amount : "))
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
        print("Goodbye!")
    else:
        print("Invalid Number")