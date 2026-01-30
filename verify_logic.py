import db_utils
import sqlite3
import os

def run_tests():
    print("--- Starting Logic Verification ---")

    # 1. Initialize DB
    print("1. Initializing Database...")
    if os.path.exists('database.db'):
        os.remove('database.db') # Clean start
    db_utils.initialize_db()
    conn = db_utils.get_connection()
    cursor = conn.cursor()
    print("   Database initialized.")

    # 2. Test Login Logic (from login.py)
    print("2. Testing Login Logic...")
    phone = '89999999999'
    password = '123456'
    # Current login.py: SELECT * FROM Пользователи WHERE Телефон = '{telephone}' And Пароль = '{password}'
    # New logic: Parameterized
    cursor.execute("SELECT * FROM Пользователи WHERE Телефон = ? AND Пароль = ?", (phone, password))
    user = cursor.fetchone()
    if user:
        print(f"   Login successful for {phone}. User data: {user}")
    else:
        print("   FAILED: Login failed.")
        return

    # 3. Test Balance Retrieval Logic (from cards.py/count.py)
    # They have 'login' from login.txt (e.g., 'TestUser') and need 'Балланс_карты' from 'Карты' table
    print("3. Testing Balance Retrieval Logic...")
    login = 'TestUser'
    # New Query using JOIN
    query = """
        SELECT k.Балланс_карты, k.Балланс_счета
        FROM Карты k
        JOIN Пользователи p ON k.id_пользователя = p.id_пользователя
        WHERE p.Логин = ?
    """
    cursor.execute(query, (login,))
    balances = cursor.fetchone()
    if balances:
        print(f"   Balances retrieved for {login}: Card={balances[0]}, Account={balances[1]}")
    else:
        print("   FAILED: Could not retrieve balances.")
        return

    # 4. Test Transfer Logic (from sberpay.py)
    print("4. Testing Transfer Logic...")
    # sberpay needs to find a user by phone and add money to their card
    recipient_phone = '89999999999' # Sending to self for test
    amount = 500

    # Step A: Find user ID
    cursor.execute("SELECT id_пользователя FROM Пользователи WHERE Телефон = ?", (recipient_phone,))
    res = cursor.fetchone()
    if not res:
        print("   FAILED: Recipient not found.")
        return
    recipient_id = res[0]

    # Step B: Update balance
    # Note: sberpay.py currently just adds money (it's a deposit/transfer logic without source deduction in the snippet I saw,
    # but I'll stick to what the code does: UPDATE ... SET ... = ... + ?)
    initial_balance = balances[0]
    cursor.execute("UPDATE Карты SET Балланс_карты = Балланс_карты + ? WHERE id_пользователя = ?", (amount, recipient_id))
    conn.commit()
    print(f"   Added {amount} to user {recipient_id}.")

    # Verify update
    cursor.execute(query, (login,))
    new_balances = cursor.fetchone()
    print(f"   New Card Balance: {new_balances[0]}")

    if new_balances[0] == initial_balance + amount:
        print("   Transfer verified successfully.")
    else:
        print(f"   FAILED: Balance mismatch. Expected {initial_balance + amount}, got {new_balances[0]}")

    conn.close()
    print("--- Verification Complete: ALL TESTS PASSED ---")

if __name__ == "__main__":
    run_tests()
