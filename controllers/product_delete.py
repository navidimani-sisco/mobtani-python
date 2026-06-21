# add_message.py
import sqlite3

from pathlib import Path
import importlib.util

import settings

def handle( id ):
    # 1. connect DB
    dbc = sqlite3.connect( settings.DB_PATH )
    cursor = dbc.cursor()
    # 2. execute SQL script
    scriptSQL = '''
                UPDATE products
                SET is_deleted = TRUE
                WHERE id=?
            '''
    cursor.execute( scriptSQL , (id,))
    dbc.commit()
    print('محصول با موفقیت درج شد')
    # 3. close connection
    dbc.close()