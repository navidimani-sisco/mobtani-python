import sqlite3
import os

from pathlib import Path
import importlib.util

import settings

def setup_database():
    # چک کردن وجود فایل دیتابیس
    if not os.path.exists(settings.DB_PATH):
        print(f"[*] ساخت دیتابیس: {settings.DB_NAME}")
        dbc = sqlite3.connect(settings.DB_PATH)
        cursor = dbc.cursor()

        # ایجاد جدول برای فرم تماس
        scriptSQL = '''
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                message TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        '''
        cursor.execute(scriptSQL)
        
        # ایجاد جدول برای محصولات
        scriptSQL = '''
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price INTEGER NOT NULL,
                description TEXT,
                is_deleted INTEGER DEFAULT FALSE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        '''
        cursor.execute(scriptSQL)
        # ایجاد جدول برای کاربران
        '''
        role description:
        0: normal
        1: admin
        '''
        scriptSQL = '''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                firstname TEXT NOT NULL,
                lastname TEXT NOT NULL,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL,
                role INTEGER DEFAULT 0,
                is_deleted INTEGER DEFAULT FALSE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        '''
        cursor.execute(scriptSQL)
        scriptSQL = '''
            INSERT INTO users(firstname, lastname, username, password, role)
            VALUES('navid', 'imani', 'navidimani', '1234', 1)
        '''
        cursor.execute(scriptSQL)

        scriptSQL = '''
            CREATE TABLE IF NOT EXISTS sessions (
                id TEXT PRIMARY KEY,
                user_id INTEGER NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                expires_at TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        '''
        cursor.execute(scriptSQL)

        # ایجاد جدول برای سبد خرید
        scriptSQL = '''
            CREATE TABLE IF NOT EXISTS basket (
                user_id INTEGER,
                product_id INTEGER,
                quantity INTEGER DEFAULT 1,
                is_deleted INTEGER DEFAULT FALSE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY (user_id, product_id)
            )
        '''
        cursor.execute(scriptSQL)
        dbc.commit()

        dbc.close()
        print("[+] دیتابیس و جدول messages با موفقیت ساخته شد.")
    else:
        print(f"[!] دیتابیس {settings.DB_NAME} از قبل وجود دارد.")

if __name__ == '__main__':
    setup_database()