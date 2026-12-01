import json

# expenses = [
#     {"id": 1, "amount": 250, "product": "Lunch", "category": "Food"}
# ]
# with open("expenses.json","w") as file:
#     json.dump(expenses,file)


with open("expenses.json","r") as file:
    expenses=json.load(file)

print(expenses)