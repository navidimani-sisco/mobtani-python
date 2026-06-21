# add_message.py
import sqlite3

from pathlib import Path
import importlib.util

from urllib.parse import parse_qs

import settings

def handle():
    # 1. connect DB
    dbc = sqlite3.connect( settings.DB_PATH )
    cursor = dbc.cursor()
    # 2. execute SQL script
    scriptSQL = '''
            SELECT * FROM messages
        '''
    cursor.execute( scriptSQL )
    # dbc.commit()
    results = cursor.fetchall() # SELECT query

    print('پیامها با موفقیت واکشی شد')
    # 3. close connection
    dbc.close()

    return results