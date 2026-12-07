def add_expenses(expenses):
    amount=float(input("Enter the amount: "))
    category=input("Enter Category: ")
    description=input("enter the description: ")
    date=input("Enter the date (YYYY-MM-DD): ")

    expense={
        "id": len(expenses)+1,
        "amount": amount,
        "category": category,
        "description": description,
        "date": date
    }

    expenses.append(expense)
    print("-------Expense added succesfully------")

def display_expenses(expenses):
    if not expenses:
        print("no expenses found")
        return
    total =0
    for expense in expenses:
        print(f"ID: {expense['id']}")
        print(f"Amout: Rs. {expense['amount']:.2f}")
        print(f"Category: {expense['category']}")
        print(f"Description: {expense['description']}")
        print(f"Date: {expense['date']}")
        print("---------------------------------")
        total = total+expense['amount']
    print(f"Total expense: RS .{total:.2f}")
    print(f"Number of expenses {len(expenses)}")


def main():
    expenses=[]

    while True:
        print("-----Expense Tracker-------")
        print("1. Add expenses")
        print("2. show Expenses")
        print("3. Exit")

        user_input=input("enter your choice: ")
        if user_input=="1":
            add_expenses(expenses)

        elif user_input=="2":
            display_expenses(expenses)

        elif user_input=="3":
            print("goodBye!")
            break
        else:
            print("invalid choice:☹️")
main()