
expenses=[]id = int(input("Enter Id: "))
amt=int(input("Enter Amount : "))
product=input("Enter the Product Name: ")
category= input("Enter the Category : ")

expenses.append({"id":id,"amount":amt,"product":product,"category":category})



# print(expenses)

# for expense in expenses:
#     print(expense)

for expense in expenses:
    print("ID:", expense["id"])
    print("Product:", expense["product"])
    print("Amount:", expense["amount"])