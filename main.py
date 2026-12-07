expenses=[]

expense1={
 "id":1,
 "amount": 500,
 "category": "food",
 "description": "breakfast",
 "date": "12-03-2026"
}

expense2={
    "id": 2,
    "amount": 1000,
    "category": "shoping",
    "description":"phurchased 2 books",
    "date":"14-03-2026"
}

expense3={
    "id":3,
     "amount": 2000,
     "category":"travel",
     "description":"went to italy",
     "date":"14-03-2026"
}

expenses.append(expense1)
expenses.append(expense2)
expenses.append(expense3)

print("--------------Personal Expense tracker-------------")
total =0
for expense in expenses:
     print(f"ID: {expense['id']}")
     print(f"Amount: {expense['amount']}")
     print(f"category: {expense['category']}")
     print(f"Description: {expense['description']}")
     print(f"date: {expense['date']}")
     print(f"----------------------")
     total=total+expense["amount"]


print(f"total expenses: rs.{total}")
print(f"Number of expense: {len(expenses)}")