# add_message.py
import sqlite3

from pathlib import Path
import importlib.util

import settings

def handle( session_id, user_id ):
    # 1. connect DB
    dbc = sqlite3.connect( settings.DB_PATH )
    cursor = dbc.cursor()
    # 2. execute SQL script
    scriptSQL = '''
                INSERT INTO sessions(id, user_id)
                VALUES(?, ?)
            '''
    cursor.execute( scriptSQL , (session_id, user_id))
    dbc.commit()
    print('سشن با موفقیت ثبت شد')
    # 3. close connection
    dbc.close()