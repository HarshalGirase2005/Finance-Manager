from database import get_connection

def set_budget(user_id, category, amount):
    with get_connection() as conn:
        conn.execute("REPLACE INTO budgets (user_id, category, amount) VALUES (?, ?, ?)", (user_id, category, amount))
        conn.commit()

def view_budget(user_id):
    with get_connection() as conn:
        budgets = conn.execute("SELECT category, amount FROM budgets WHERE user_id=?", (user_id,))
        print("\n--- Budget ---")
        for category, amount in budgets:
            print(f"{category}: ${amount:.2f}")
