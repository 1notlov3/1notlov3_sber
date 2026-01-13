import sqlite3
import os
import db_utils
import unittest

class TestDBInteraction(unittest.TestCase):
    def setUp(self):
        # Remove existing db to start fresh
        if os.path.exists('database.db'):
            os.remove('database.db')
        db_utils.init_db()

    def test_tables_created(self):
        conn = db_utils.get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='Пользователи'")
        self.assertIsNotNone(cursor.fetchone())

        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='Карты'")
        self.assertIsNotNone(cursor.fetchone())

        cursor.execute("SELECT name FROM sqlite_master WHERE type='view' AND name='Балланс'")
        self.assertIsNotNone(cursor.fetchone())

        conn.close()

    def test_default_user(self):
        conn = db_utils.get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM Пользователи WHERE Телефон = '89999999999'")
        user = cursor.fetchone()
        self.assertIsNotNone(user)
        self.assertEqual(user[1], '89999999999')
        self.assertEqual(user[2], '123456')
        self.assertEqual(user[3], 'TestUser')

        conn.close()

    def test_login_query(self):
        conn = db_utils.get_connection()
        cursor = conn.cursor()

        telephone = '89999999999'
        password = '123456'

        cursor.execute("SELECT * FROM Пользователи WHERE Телефон = ? And Пароль = ?", (telephone, password))
        result = cursor.fetchone()
        self.assertIsNotNone(result)

        conn.close()

if __name__ == '__main__':
    unittest.main()
