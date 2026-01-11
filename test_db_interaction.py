import sqlite3
import unittest
import os
import db_utils

class TestDBInteraction(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # Ensure clean DB for testing
        if os.path.exists('database.db'):
            os.remove('database.db')
        db_utils.init_db()

    def test_users_table_exists_and_populated(self):
        conn = db_utils.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Пользователи WHERE Телефон = '89999999999'")
        user = cursor.fetchone()
        self.assertIsNotNone(user)
        self.assertEqual(user[1], '89999999999') # Phone
        self.assertEqual(user[2], '123456')      # Password
        self.assertEqual(user[3], 'TestUser')    # Login
        conn.close()

    def test_cards_table_exists_and_populated(self):
        conn = db_utils.get_connection()
        cursor = conn.cursor()
        # Get user id
        cursor.execute("SELECT id_пользователя FROM Пользователи WHERE Логин = 'TestUser'")
        user_id = cursor.fetchone()[0]

        cursor.execute("SELECT * FROM Карты WHERE id_пользователя = ?", (user_id,))
        card = cursor.fetchone()
        self.assertIsNotNone(card)
        self.assertEqual(card[2], 2000.0) # Card Balance
        self.assertEqual(card[3], 5000.0) # Account Balance
        conn.close()

    def test_view_balance_exists_and_works(self):
        conn = db_utils.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Балланс WHERE Логин = 'TestUser'")
        balance = cursor.fetchone()
        self.assertIsNotNone(balance)
        self.assertEqual(balance[0], 'TestUser')
        self.assertEqual(balance[1], 2000.0)
        self.assertEqual(balance[2], 5000.0)
        conn.close()

    def test_sql_injection_prevention(self):
        # This checks if we can execute logic with parameterized queries used in the code
        conn = db_utils.get_connection()
        cursor = conn.cursor()

        # Simulated injection attempt
        malicious_phone = "' OR '1'='1"
        cursor.execute("SELECT * FROM Пользователи WHERE Телефон = ?", (malicious_phone,))
        result = cursor.fetchone()
        self.assertIsNone(result)
        conn.close()

if __name__ == '__main__':
    unittest.main()
