import db_utils
import os

def test_connection():
    print("Testing connection...")
    conn = db_utils.get_connection()
    assert conn is not None
    conn.close()
    print("Connection OK")

def test_user_query():
    print("Testing user query...")
    conn = db_utils.get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Пользователи WHERE Телефон = ? AND Пароль = ?", ('89999999999', '123456'))
    user = cursor.fetchone()
    assert user is not None
    assert user[1] == '89999999999'
    print("User query OK")

def test_balance_query():
    print("Testing balance query...")
    conn = db_utils.get_connection()
    cursor = conn.cursor()
    # Assuming user is logged in as 'TestUser' (from login.txt equivalent)
    login = 'TestUser'
    cursor.execute("""
        SELECT k.Балланс_карты, k.Балланс_счета
        FROM Карты k
        JOIN Пользователи p ON k.id_пользователя = p.id_пользователя
        WHERE p.Логин = ?
    """, (login,))
    res = cursor.fetchone()
    assert res is not None
    print(f"Balance: Card={res[0]}, Account={res[1]}")
    assert res[0] == 10000.0
    print("Balance query OK")

def test_transfer_logic():
    print("Testing transfer logic (simulation)...")
    conn = db_utils.get_connection()
    cursor = conn.cursor()

    sender_phone = '89999999999'
    recipient_phone = '89999999999' # Self transfer for testing
    amount = 100

    # Get sender ID
    cursor.execute("SELECT id_пользователя FROM Пользователи WHERE Телефон = ?", (sender_phone,))
    sender = cursor.fetchone()
    assert sender is not None
    sender_id = sender[0]

    # Check balance
    cursor.execute("SELECT Балланс_карты FROM Карты WHERE id_пользователя = ?", (sender_id,))
    balance = cursor.fetchone()[0]
    assert balance >= amount

    # Deduct
    cursor.execute("UPDATE Карты SET Балланс_карты = Балланс_карты - ? WHERE id_пользователя = ?", (amount, sender_id))

    # Add (to same user in this test case, effectively net 0, but logic holds)
    cursor.execute("SELECT id_пользователя FROM Пользователи WHERE Телефон = ?", (recipient_phone,))
    recipient = cursor.fetchone()
    assert recipient is not None
    recipient_id = recipient[0]

    cursor.execute("UPDATE Карты SET Балланс_карты = Балланс_карты + ? WHERE id_пользователя = ?", (amount, recipient_id))
    conn.commit()

    # Verify balance is same (since self transfer)
    cursor.execute("SELECT Балланс_карты FROM Карты WHERE id_пользователя = ?", (sender_id,))
    new_balance = cursor.fetchone()[0]
    print(f"Old balance: {balance}, New balance: {new_balance}")
    assert new_balance == balance

    print("Transfer logic OK")

if __name__ == "__main__":
    test_connection()
    test_user_query()
    test_balance_query()
    test_transfer_logic()
