# add_message.py
import sqlite3

from pathlib import Path
import importlib.util

import settings

def handle( product_id ):
    # 1. connect DB
    dbc = sqlite3.connect( settings.DB_PATH )
    cursor = dbc.cursor()
    # 2. execute SQL script
    print(data)
    scriptSQL = '''
                INSERT INTO basket(user_id, product_id)
                VALUES(?, ?)
            '''
    cursor.execute( scriptSQL , (1, product_id))
    dbc.commit()
    print('محصول با موفقیت درج شد')
    # 3. close connection
    dbc.close()