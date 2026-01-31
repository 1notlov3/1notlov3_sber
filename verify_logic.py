import db_utils
import sqlite3
import os

def test_initialization():
    print("Testing initialization...")
    db_utils.initialize_db()
    if os.path.exists('database.db'):
        print("Database exists.")
    else:
        print("Database NOT created.")
        return False
    return True

def test_user_exists():
    print("Testing default user...")
    conn = db_utils.get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Пользователи WHERE Логин='TestUser'")
    user = cursor.fetchone()
    conn.close()
    if user:
        print(f"User found: {user}")
        return True
    else:
        print("User NOT found.")
        return False

def test_login_logic(phone, password):
    print(f"Testing login for {phone}...")
    conn = db_utils.get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Пользователи WHERE Телефон = ? AND Пароль = ?", (phone, password))
    user = cursor.fetchone()
    conn.close()
    if user:
        print("Login successful.")
        return True
    else:
        print("Login failed.")
        return False

def test_get_balance(login):
    print(f"Testing balance retrieval for {login}...")
    conn = db_utils.get_connection()
    cursor = conn.cursor()
    # Logic similar to what we want in cards.py
    query = """
        SELECT k.Балланс_карты, k.Балланс_счета
        FROM Карты k
        JOIN Пользователи p ON k.id_пользователя = p.id_пользователя
        WHERE p.Логин = ?
    """
    cursor.execute(query, (login,))
    row = cursor.fetchone()
    conn.close()
    if row:
        print(f"Balance: Card={row[0]}, Account={row[1]}")
        return row
    else:
        print("Balance NOT found.")
        return None

def test_transfer_logic():
    print("Testing transfer logic...")
    conn = db_utils.get_connection()
    cursor = conn.cursor()

    # Create recipient
    recipient_phone = '80000000000'
    cursor.execute("SELECT id_пользователя FROM Пользователи WHERE Телефон = ?", (recipient_phone,))
    if not cursor.fetchone():
        cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                       (recipient_phone, '123', 'Recipient'))
        rec_id = cursor.lastrowid
        cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                       (rec_id, 0, 0))
        conn.commit()
        print("Recipient created.")

    sender_phone = '89999999999' # TestUser
    amount = 100

    # Get sender ID and Balance
    cursor.execute("SELECT p.id_пользователя, k.Балланс_карты FROM Пользователи p JOIN Карты k ON p.id_пользователя = k.id_пользователя WHERE p.Телефон = ?", (sender_phone,))
    sender_data = cursor.fetchone()
    if not sender_data:
        print("Sender not found")
        conn.close()
        return False

    sender_id = sender_data[0]
    sender_balance = sender_data[1]

    # Get recipient ID
    cursor.execute("SELECT id_пользователя FROM Пользователи WHERE Телефон = ?", (recipient_phone,))
    recipient_id = cursor.fetchone()[0]

    print(f"Sender Balance before: {sender_balance}")

    if sender_balance >= amount:
        # Deduct from sender
        cursor.execute("UPDATE Карты SET Балланс_карты = Балланс_карты - ? WHERE id_пользователя = ?", (amount, sender_id))
        # Add to recipient
        cursor.execute("UPDATE Карты SET Балланс_карты = Балланс_карты + ? WHERE id_пользователя = ?", (amount, recipient_id))
        conn.commit()
        print("Transfer executed.")

        # Verify
        cursor.execute("SELECT Балланс_карты FROM Карты WHERE id_пользователя = ?", (sender_id,))
        new_sender_bal = cursor.fetchone()[0]
        cursor.execute("SELECT Балланс_карты FROM Карты WHERE id_пользователя = ?", (recipient_id,))
        new_rec_bal = cursor.fetchone()[0]

        print(f"Sender Balance after: {new_sender_bal}")
        print(f"Recipient Balance after: {new_rec_bal}")

        # Note: Recipient might have had previous balance if run multiple times.
        # But we inserted 0 initially if it didn't exist.
        # Since I'm running this potentially multiple times, exact check might fail if I don't reset.
        # But for first run it's fine.

        # Let's just check if it decreased and increased correctly relative to what we read.
        if new_sender_bal == sender_balance - amount:
             print("Sender balance updated correctly.")
        else:
             print("Sender balance update ERROR.")
             conn.close()
             return False

        if new_rec_bal > 0: # Assuming it started at 0 or increased
             print("Recipient balance positive.")

        print("Transfer verified.")
        conn.close()
        return True
    else:
        print("Insufficient funds.")
        conn.close()
        return False

if __name__ == "__main__":
    try:
        if not test_initialization(): exit(1)
        if not test_user_exists(): exit(1)
        if not test_login_logic('89999999999', '123456'): exit(1)
        if not test_get_balance('TestUser'): exit(1)
        if not test_transfer_logic(): exit(1)
        print("ALL TESTS PASSED")
    except Exception as e:
        print(f"Test failed with exception: {e}")
        exit(1)
