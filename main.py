def add_expenses(expenses,exp_id):
    amount=float(input("Enter the amount: "))
    category=input("Enter Category: ")
    description=input("enter the description: ")
    date=input("Enter the date (YYYY-MM-DD): ")

    expense={
        "id": exp_id,
        "amount": amount,
        "category": category,
        "description": description,
        "date": date
    }

    expenses.append(expense)
    print("-------Expense added succesfully------")
    return exp_id+1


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
def delete_expense(expenses):
    if not expenses:
        print("There is no expenses to Delete")
        return
    expense_id=int(input("enter the expense ID to delete"))

    for expense in expenses:
        if expense['id']==expense_id:
            print("Expense succesfully deleted!!!..")
            print(f"Deleted expesne is: { expense['category']}- Rs. {expense['amount']} ")
            expenses.remove(expense)
            return 
    print("Expense ID did not found")



def main():
    expenses=[]
    exp_id=1

    while True:
        print("-----Expense Tracker-------")
        print("1. Add expenses")
        print("2. show Expenses")
        print("3. delete Expenses")
        print("4. Exit")

        user_input=input("enter your choice: ")
        if user_input=="1":
           exp_id= add_expenses(expenses,exp_id)

        elif user_input=="2":
            display_expenses(expenses)
        elif user_input=='3':
            delete_expense(expenses)

        elif user_input=="4":
            print("goodBye!")
            break
        else:
            print("invalid choice:☹️")
main()