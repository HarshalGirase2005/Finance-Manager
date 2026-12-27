from datetime import datetime
from database import get_connection

def add_transaction(user_id, amount, category, t_type):
    with get_connection() as conn:
        conn.execute('''
            INSERT INTO transactions (user_id, amount, category, type, date)
            VALUES (?, ?, ?, ?, ?)''', 
            (user_id, amount, category, t_type, datetime.now().strftime("%Y-%m-%d")))
        conn.commit()

def get_transactions(user_id):
    with get_connection() as conn:
        return conn.execute("SELECT * FROM transactions WHERE user_id=?", (user_id,)).fetchall()
