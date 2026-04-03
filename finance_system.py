import json
from datetime import datetime
import os

DATA_FILE = 'data.json'
if not os.path.exists(DATA_FILE):
    initial_data={
        "users":[
            {"id":1,"name":'Admin',"email":"rohitha7123@gmail.com",'role':'Admin'},
            {'id':2,'name':'Viewer','email':'siri7@gmail.com','role':'Viewer'}
        ],
        'transactions':[]
    }
    with open(DATA_FILE,'w') as f:
        json.dump(initial_data,f,indent=4)

def load_data():
    with open(DATA_FILE,'r') as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE,'w') as f:
        json.dump(data,f,indent=4)

roles=['Viewer','Analyst','Admin']
permissions={
    'Viewer':['view','summary'],
    'Analyst':['view','summary','filter'],
    'Admin':['view','summary','filter','add','update','delete']
}

def check_permission(role,action):
    if action in permissions.get(role,[]):
        return True
    else:
        print(f'Action {action} is not allowed')
        return False

def main():
    print("====================================")
    print("    Welcome to Finance System")
    print("====================================")
    print("Roles Available: Admin, Analyst, Viewer")
    data = load_data()
    user_role = input("Select your role (Viewer/Analyst/Admin): ").capitalize()
    if user_role not in roles:
        print("Invalid role. Defaulting to Viewer")
        user_role = "Viewer"
    user_id = 1 if user_role == "Admin" else 2
    while True:
        print("\n--- MENU ---")
        print("1. View Transactions")
        print("2. Add Transaction")
        print("3. View Summary")
        print("4. Filter Transactions")
        print("5. Update Transaction")
        print("6. Delete Transaction")
        print("7. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            if check_permission(user_role, "view"):
                view_transactions(data)
        elif choice == "2":
            if check_permission(user_role, "add"):
                add_transaction(data, user_id)
        elif choice == "3":
            if check_permission(user_role, "summary"):
                summary(data)
        elif choice == "4":
            if check_permission(user_role, "filter"):
                filter_transactions(data)
        elif choice == "5":
            if check_permission(user_role, "update"):
                update_transaction(data)
        elif choice == "6":
            if check_permission(user_role, "delete"):
                delete_transaction(data)
        elif choice == "7":
            print("Exiting program...")
            break
        else:
            print("Invalid choice!!!")
            print('Please enter a valid choice.')
def view_transactions(data):
    if not data['transactions']:
        print('No transactions found')
        return
    print("\n--- Transactions ---")
    for t in data['transactions']:
        print(f"ID: {t['id']}, Amount: {t['amount']}, Type: {t['type']}, "
              f"Category: {t['category']}, Date: {t['date']}, Notes: {t['notes']}")


def add_transaction(data, user_id):
    try:
        amount = float(input("Enter amount (e.g., 500): "))
        t_type = input("Enter type (income/expense): ").lower()
        if t_type not in ["income", "expense"]:
            print("Invalid type! Must be income or expense.")
            return
        category = input("Enter category (e.g., Food, Salary): ")
        notes = input("Enter notes (optional): ")
        transaction = {
            "id": len(data["transactions"]) + 1,
            "user_id": user_id,
            "amount": amount,
            "type": t_type,
            "category": category,
            "date": datetime.now().strftime("%Y-%m-%d"),
            "notes": notes
        }
        data["transactions"].append(transaction)
        save_data(data)
        print("Transaction added successfully!")

    except ValueError:
        print("Amount must be a number!")

def summary(data):
    total_income = 0
    total_expense = 0
    for t in data["transactions"]:
        if t["type"] == "income":
            total_income += t["amount"]
        elif t["type"] == "expense":
            total_expense += t["amount"]
    balance = total_income - total_expense
    print("\n--- Financial Summary ---")
    print(f"Total Income: {total_income}")
    print(f"Total Expense: {total_expense}")
    print(f"Balance: {balance}")
    categories = {}
    for t in data["transactions"]:
        cat = t["category"]
        categories[cat] = categories.get(cat, 0) + t["amount"]
    print("\nCategory-wise Breakdown:")
    for cat, amt in categories.items():
        print(f"{cat}: {amt}")

def filter_transactions(data):
    t_type = input("Filter by type (income/expense/all): ").lower()
    category = input("Filter by category (leave blank for all): ").lower()
    filtered = data["transactions"]
    if t_type in ["income", "expense"]:
        filtered = [t for t in filtered if t["type"] == t_type]
    if category:
        filtered = [t for t in filtered if t["category"].lower() == category]
    if not filtered:
        print("No transactions found for given filters.")
        return
    print("\n--- Filtered Transactions ---")
    for t in filtered:
        print(f"ID: {t['id']}, Amount: {t['amount']}, Type: {t['type']}, "
              f"Category: {t['category']}, Date: {t['date']}, Notes: {t['notes']}")

def update_transaction(data):
    try:
        tid = int(input("Enter Transaction ID to update: "))
        for t in data["transactions"]:
            if t["id"] == tid:
                print("Leave blank to keep old value")
                amount = input(f"Amount ({t['amount']}): ")
                if amount:
                    t["amount"] = float(amount)
                t_type = input(f"Type ({t['type']}): ").lower()
                if t_type in ["income", "expense"]:
                    t["type"] = t_type
                category = input(f"Category ({t['category']}): ")
                if category:
                    t["category"] = category
                notes = input(f"Notes ({t['notes']}): ")
                if notes:
                    t["notes"] = notes
                save_data(data)
                print("Transaction updated successfully!")
                return
        print("Transaction ID not found")
    except ValueError:
        print("Invalid input")

def delete_transaction(data):
    try:
        tid = int(input("Enter Transaction ID to delete: "))
        for t in data["transactions"]:
            if t["id"] == tid:
                data["transactions"].remove(t)
                save_data(data)
                print("Transaction deleted successfully!")
                return
        print("Transaction ID not found")
    except ValueError:
        print("Invalid input")

if __name__=='__main__':
    main()