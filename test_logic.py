import db_utils
import sqlite3
import os

def run_tests():
    print("Running tests...")

    # 1. Initialize DB
    conn = db_utils.get_connection()
    print("DB initialized/connected.")

    cursor = conn.cursor()

    # 2. Verify Default User
    cursor.execute("SELECT * FROM Пользователи WHERE Логин = 'TestUser'")
    user = cursor.fetchone()
    if user:
        print("Default user found:", user)
    else:
        print("FAIL: Default user not found.")
        return

    # 3. Verify Login Logic
    phone = '89999999999'
    password = '123456'
    cursor.execute("SELECT * FROM Пользователи WHERE Телефон = ? And Пароль = ?", (phone, password))
    login_user = cursor.fetchone()
    if login_user:
        print("PASS: Login successful with correct credentials.")
    else:
        print("FAIL: Login failed with correct credentials.")

    cursor.execute("SELECT * FROM Пользователи WHERE Телефон = ? And Пароль = ?", (phone, 'wrongpass'))
    bad_login_user = cursor.fetchone()
    if not bad_login_user:
        print("PASS: Login failed with incorrect credentials.")
    else:
        print("FAIL: Login successful with INCORRECT credentials.")


    # 4. Create a Recipient User
    cursor.execute("SELECT * FROM Пользователи WHERE Логин = 'RecipientUser'")
    recipient = cursor.fetchone()
    if not recipient:
        cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                       ('80000000000', '123', 'RecipientUser'))
        recipient_id = cursor.lastrowid
        cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                       (recipient_id, 0.0, 0.0))
        conn.commit()
        print("Recipient user created.")
    else:
        print("Recipient user already exists.")

    # Get IDs
    cursor.execute("SELECT id_пользователя FROM Пользователи WHERE Логин = 'TestUser'")
    sender_id = cursor.fetchone()[0]

    cursor.execute("SELECT id_пользователя FROM Пользователи WHERE Логин = 'RecipientUser'")
    recipient_id = cursor.fetchone()[0]

    # Get initial balances
    cursor.execute("SELECT Балланс_карты FROM Карты WHERE id_пользователя = ?", (sender_id,))
    sender_bal_start = cursor.fetchone()[0]

    cursor.execute("SELECT Балланс_карты FROM Карты WHERE id_пользователя = ?", (recipient_id,))
    recipient_bal_start = cursor.fetchone()[0]

    print(f"Start Balances: Sender={sender_bal_start}, Recipient={recipient_bal_start}")

    # 5. Simulate Transfer Logic (from sberpay.py)
    amount = 500.0
    if sender_bal_start >= amount:
        try:
            cursor.execute("UPDATE Карты SET Балланс_карты = Балланс_карты - ? WHERE id_пользователя = ?", (amount, sender_id))
            cursor.execute("UPDATE Карты SET Балланс_карты = Балланс_карты + ? WHERE id_пользователя = ?", (amount, recipient_id))
            conn.commit()
            print(f"Transferred {amount} successfully.")
        except Exception as e:
            conn.rollback()
            print(f"Transfer failed: {e}")
    else:
        print("Insufficient funds for test transfer.")

    # 6. Check Final Balances
    cursor.execute("SELECT Балланс_карты FROM Карты WHERE id_пользователя = ?", (sender_id,))
    sender_bal_end = cursor.fetchone()[0]

    cursor.execute("SELECT Балланс_карты FROM Карты WHERE id_пользователя = ?", (recipient_id,))
    recipient_bal_end = cursor.fetchone()[0]

    print(f"End Balances: Sender={sender_bal_end}, Recipient={recipient_bal_end}")

    if sender_bal_end == sender_bal_start - amount and recipient_bal_end == recipient_bal_start + amount:
        print("PASS: Transfer logic verified.")
    else:
        print("FAIL: Balance mismatch.")

    conn.close()

if __name__ == "__main__":
    run_tests()
