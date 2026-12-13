import json
import os
import math 
from datetime import datetime 
FILE_NAME="expenses.json"

def validate_amount(value):
    amount=float(value)
    if not math.isfinite(amount):
        raise ValueError("Amount should be a finite number ")
    if amount <=0:
        raise ValueError("Amount should be greater than zero")
    return amount

def validate_text(text,field_name):
    value=text.strip()

    if not value:
        raise ValueError(f"{field_name} cant be empty: ")
    return value

def validate_date(value):
    value=value.strip()

    date=datetime.strptime(value,"%Y-%m-%d")

    return date.strftime("%Y-%m-%d")
    

def add_expenses(expenses,exp_id):
    try:
      amount=validate_amount(input("Enter the amount: "))
      category=validate_text(input("Enter the category: "),"Category")
      description=validate_text(input("enter the Description: "), "Description")
      date=validate_date(input("enter the Date: "))
    except ValueError as error:
      print(f"Invalid Input: {error}")
      return exp_id
    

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
    
    try:
        expense_id=int(input("enter the Expense ID which you want to delete"))
        if expense_id<=0:
            raise ValueError("Expense ID must be greater that Zero")

    except ValueError as error:
        print(f"Invalid ID: {error}")
        return# doubt 


    for expense in expenses:
        if expense['id']==expense_id:
            print("Expense succesfully deleted!!!..")
            print(f"Deleted expesne is: { expense['category']}- Rs. {expense['amount']} ")
            expenses.remove(expense)
            return 
    print("Expense ID did not found")


def category_matching(expenses):
    try:
        category=validate_text(input("enter the category"),"Category").lower()
    except ValueError as error:
        print(error)
        return

   
    matching_category=[
        expense for expense in expenses
        if expense['category'].strip().lower()==category
    ]

    print("matching result are...!!")
    display_expenses(matching_category)


def monthly_report(expenses):
      try:
        month=input("Enter the date in YYYY-MM format")
        date=datetime.strptime(month,"%Y-%m")
        month=date.strftime("%Y-%m")

      except ValueError:
         print("Enter the corect date format")
         return 
  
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
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)
            expenses = data["expenses"]
            exp_id = data["exp_id"]

        if not isinstance(expenses, list):
            raise ValueError("Expenses must be a list")
        if type(exp_id) is not int or exp_id <= 0:
            raise ValueError("Invalid Expense ID counter")

    except FileNotFoundError:
            return [], 1    

    except (ValueError, KeyError, TypeError) as error:
        print(f"Invalid expense file: {error}")
        raise

    
    except OSError as error:
        print(f"Unable to read expense file: {error}")
        raise

    

    else:
        return expenses, exp_id
    
def main():
   try:
    expenses, exp_id=load_expenses()

   except (ValueError,KeyError,TypeError,OSError)as error:
    print("can not start  the expense tracker")
    print("check your expense .json file.")
    return 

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