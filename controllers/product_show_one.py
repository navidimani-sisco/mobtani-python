import sqlite3

from pathlib import Path
import importlib.util

import settings

def handle( id ):
    # 1. connect DB
    dbc = sqlite3.connect( settings.DB_PATH )
    dbc.row_factory = sqlite3.Row # before creating new cursor
    cursor = dbc.cursor()    
    # 2. execute SQL script
    scriptSQL = '''
            SELECT * FROM products
            WHERE id = ?
        '''
    cursor.execute( scriptSQL, (id,) )
    # dbc.commit()
    row = cursor.fetchone() # only in SELECT query    
    result = dict(row)

    print('محصولات با موفقیت واکشی شد')
    # 3. close connection
    dbc.close()

    return result