import sqlite3

from pathlib import Path
import importlib.util

import settings

def handle( data ):
    # 1. connect DB
    dbc = sqlite3.connect( settings.DB_PATH )
    dbc.row_factory = sqlite3.Row # before creating new cursor
    cursor = dbc.cursor()    
    # 2. execute SQL script
    scriptSQL = '''
            SELECT * FROM users
            WHERE username = ? AND password = ?
        '''
    cursor.execute( scriptSQL, (data['username'][0],data['password'][0]) )
    # dbc.commit()
    row = cursor.fetchone() # only in SELECT query

    print('محصولات با موفقیت واکشی شد')
    # 3. close connection
    dbc.close()
    if row:
        result = dict(row)
        return result
    else:
        return row # None