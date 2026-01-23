import unittest
import db_utils
import os

class TestCoreLogic(unittest.TestCase):

    def setUp(self):
        # Ensure database is initialized
        db_utils.initialize_db()
        self.conn = db_utils.get_connection()
        self.cursor = self.conn.cursor()

    def tearDown(self):
        self.conn.close()

    def test_user_exists(self):
        """Test that the default user exists."""
        self.cursor.execute("SELECT * FROM Пользователи WHERE Телефон = ?", ('89999999999',))
        user = self.cursor.fetchone()
        self.assertIsNotNone(user)
        self.assertEqual(user[2], '123456') # Password
        self.assertEqual(user[3], 'TestUser') # Login

    def test_balance_retrieval(self):
        """Test retrieving balance for the default user."""
        self.cursor.execute("SELECT id_пользователя FROM Пользователи WHERE Телефон = ?", ('89999999999',))
        user_id = self.cursor.fetchone()[0]

        self.cursor.execute("SELECT Балланс_карты, Балланс_счета FROM Карты WHERE id_пользователя = ?", (user_id,))
        balance = self.cursor.fetchone()
        self.assertIsNotNone(balance)
        self.assertEqual(balance[0], 50000.0)
        self.assertEqual(balance[1], 10000.0)

    def test_transfer_money(self):
        """Test money transfer logic (simulation)."""
        # Create a recipient
        self.cursor.execute("INSERT OR IGNORE INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                       ('80000000000', 'password', 'Recipient'))
        self.conn.commit()

        self.cursor.execute("SELECT id_пользователя FROM Пользователи WHERE Телефон = ?", ('80000000000',))
        recipient_id = self.cursor.fetchone()[0]

        # Ensure recipient has a card entry
        self.cursor.execute("INSERT OR IGNORE INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                       (recipient_id, 0.0, 0.0))
        self.conn.commit()

        # Sender (TestUser)
        sender_phone = '89999999999'
        self.cursor.execute("SELECT id_пользователя FROM Пользователи WHERE Телефон = ?", (sender_phone,))
        sender_id = self.cursor.fetchone()[0]

        amount = 1000.0

        # Perform transfer
        # 1. Deduct from sender
        self.cursor.execute("UPDATE Карты SET Балланс_карты = Балланс_карты - ? WHERE id_пользователя = ?", (amount, sender_id))
        # 2. Add to recipient
        self.cursor.execute("UPDATE Карты SET Балланс_карты = Балланс_карты + ? WHERE id_пользователя = ?", (amount, recipient_id))
        self.conn.commit()

        # Verify
        self.cursor.execute("SELECT Балланс_карты FROM Карты WHERE id_пользователя = ?", (sender_id,))
        new_sender_balance = self.cursor.fetchone()[0]
        self.assertEqual(new_sender_balance, 49000.0)

        self.cursor.execute("SELECT Балланс_карты FROM Карты WHERE id_пользователя = ?", (recipient_id,))
        new_recipient_balance = self.cursor.fetchone()[0]
        self.assertEqual(new_recipient_balance, 1000.0)

if __name__ == '__main__':
    unittest.main()
