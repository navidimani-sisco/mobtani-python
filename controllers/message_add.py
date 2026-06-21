# add_message.py
import sqlite3

from pathlib import Path
import importlib.util

from urllib.parse import parse_qs

import settings

def handle( body ):
    # 1. connect DB
    dbc = sqlite3.connect( settings.DB_PATH )
    cursor = dbc.cursor()
    # 2. execute SQL script
    # message = ('reza razavi', 'reza@yahoo.com', 'سایت خالی به چه درد می خوره؟') # tupple
    data = parse_qs(body)
    print(data)
    scriptSQL = '''
                INSERT INTO messages(name, email, message)
                VALUES(?, ?, ?)
            '''
    cursor.execute( scriptSQL , (data['name'][0], data['email'][0], data['message'][0]))
    dbc.commit()
    print('پیام با موفقیت درج شد')
    # print( body )
    # 3. close connection
    dbc.close()
