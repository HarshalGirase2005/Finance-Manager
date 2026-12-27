from database import init_db
from auth import register, login
from finance import add_transaction, get_transactions
from reports import generate_report
from budget import set_budget, view_budget

def main():
    init_db()
    print("Welcome to the Personal Finance Manager!")
    user_id = None

    while not user_id:
        print("\n1. Register\n2. Login")
        choice = input("Choose an option: ")
        if choice == '1':
            register(input("Username: "), input("Password: "))
        elif choice == '2':
            user_id = login(input("Username: "), input("Password: "))
            if not user_id:
                print("Invalid credentials.")

    while True:
        print("\n1. Add Income\n2. Add Expense\n3. View Transactions\n4. Generate Report\n5. Set Budget\n6. View Budget\n7. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            add_transaction(user_id, float(input("Amount: ")), input("Category: "), "income")
        elif choice == '2':
            add_transaction(user_id, float(input("Amount: ")), input("Category: "), "expense")
        elif choice == '3':
            for tx in get_transactions(user_id):
                print(tx)
        elif choice == '4':
            generate_report(user_id)
        elif choice == '5':
            set_budget(user_id, input("Category: "), float(input("Amount: ")))
        elif choice == '6':
            view_budget(user_id)
        elif choice == '7':
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()
