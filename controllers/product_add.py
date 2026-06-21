# add_message.py
import sqlite3

from pathlib import Path
import importlib.util

import settings

def handle( data ):
    # 1. connect DB
    dbc = sqlite3.connect( settings.DB_PATH )
    cursor = dbc.cursor()
    # 2. execute SQL script
    print(data)
    scriptSQL = '''
                INSERT INTO products(name, price, description)
                VALUES(?, ?, ?)
            '''
    cursor.execute( scriptSQL , (data['name'][0], data['price'][0], data['description'][0]))
    dbc.commit()
    print('محصول با موفقیت درج شد')
    # 3. close connection
    dbc.close()