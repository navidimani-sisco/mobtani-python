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
                INSERT INTO users(firstname, lastname, username, password)
                VALUES(?, ?, ?, ?)
            '''
    cursor.execute( scriptSQL , (data['firstname'][0], data['lastname'][0], data['username'][0], data['password'][0]))
    dbc.commit()
    print('محصول با موفقیت درج شد')
    # 3. close connection
    dbc.close()