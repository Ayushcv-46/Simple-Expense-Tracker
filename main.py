import json
import os
FILE_NAME="expenses.json"


def add_expenses(expenses,exp_id):
    amount=float(input("Enter the amount: "))
    category=input("Enter Category: ")
    description=input("enter the description: ")
    date=input("Enter the date (YYYY-MM-DD): ").strip()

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


def category_matching(expenses):
    category=input("enter the category..").strip().lower()

    matching_category=[
        expense for expense in expenses
        if expense['category'].strip().lower()==category
    ]

    print("matching result are...!!")
    display_expenses(matching_category)


def monthly_report(expenses):
    month=input("enter the Month(YYYY-MM)").strip()

    matching_date=[
        expense for expense in expenses
        if expense['date'].strip()[:7]==month
    ]
    print(f"-------Monthly_reportof {month} is: ")
    display_expenses(matching_date)

def save_expense(expenses,exp_id):
    data={
        "expenses":expenses,
        "exp_id":exp_id
    }

    with open(FILE_NAME, "w",encoding="utf-8") as file:
        json.dump(data,file,indent=4)

def load_expenses():
    if not os.path.exists(FILE_NAME):
        return [],1

    with open(FILE_NAME,"r",encoding="utf-8") as file:
      data=  json.load(file)


    return data["expenses"], data["exp_id"]


def main():
    expenses, exp_id = load_expenses()

    while True:
        print("-----Expense Tracker-------")
        print("1. Add expenses")
        print("2. show Expenses")
        print("3. delete Expenses")
        print("4. Serach By category")
        print("5. Monthly report")
        print("6. Exit")

        user_input=input("enter your choice: ").strip()
        if user_input=="1":
           exp_id= add_expenses(expenses,exp_id)
           save_expense(expenses,exp_id)

        elif user_input=="2":
            display_expenses(expenses)

        elif user_input=='3':
            delete_expense(expenses)
            save_expense(expenses,exp_id)

        elif user_input=='4':
             category_matching(expenses)

        elif user_input=='5':
             monthly_report(expenses)

        elif user_input=="6":
            print("goodBye!")
            break
        else:
            print("invalid choice:☹️")
main()