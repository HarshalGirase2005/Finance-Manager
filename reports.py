from database import get_connection

def generate_report(user_id):
    with get_connection() as conn:
        income = conn.execute("SELECT SUM(amount) FROM transactions WHERE user_id=? AND type='income'", (user_id,)).fetchone()[0] or 0
        expense = conn.execute("SELECT SUM(amount) FROM transactions WHERE user_id=? AND type='expense'", (user_id,)).fetchone()[0] or 0

        print("\n--- Financial Report ---")
        print(f"Total Income:   ${income:.2f}")
        print(f"Total Expenses: ${expense:.2f}")
        print(f"Net Balance:    ${income - expense:.2f}")
