import sqlite3

from pathlib import Path
import importlib.util

import settings

def handle():
    # 1. connect DB
    dbc = sqlite3.connect( settings.DB_PATH )
    dbc.row_factory = sqlite3.Row # before creating new cursor
    cursor = dbc.cursor()
    # 2. execute SQL script
    scriptSQL = '''
            SELECT * FROM products
            WHERE is_deleted = FALSE
        '''
    cursor.execute( scriptSQL )
    # dbc.commit()
    rows = cursor.fetchall()  # only in SELECT query
    results = [dict(row) for row in rows]

    print('محصولات با موفقیت واکشی شد')
    # 3. close connection
    dbc.close()

    return results