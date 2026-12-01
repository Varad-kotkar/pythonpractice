'''We will build the delete feature step by step.

Write a for loop that searches through expenses and checks whether an expense has ID 2.

Use this condition inside your loop:
if expense["id"] == 2:'''

expenses=[]
id = int(input("Enter Id: "))
amt=int(input("Enter Amount : "))
product=input("Enter the Product Name: ")
category= input("Enter the Category : ")

expenses.append({"id":id,"amount":amt,"product":product,"category":category})
for expense in  expenses:
    if expense["id"] == 2:
        expenses.remove(expense)

print(expenses)