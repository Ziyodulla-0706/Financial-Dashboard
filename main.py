import sqlite3
conn = sqlite3.connect('fin.db')
cursor = conn.cursor()
cursor.execute ('''
        CREATE TABLE IF NOT EXISTS fin(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        income INTEGER NOT NULL,
        expence INTEGER NOT NULL                        
                         )        
 ''' )
cursor.execute('INSERT INTO fin.db ( name, income, expences)VALUES (?, ?, ?), ' ('Ziyodulla', 1000$, 800$))
cursor.execute('INSERT INTO fin.db ( name, income, expences)VALUES (?, ?, ?), ' ('Bobur', 700$, 600$))
cursor.execute('INSERT INTO fin.db ( name, income, expences)VALUES (?, ?, ?), ' ('Javohir', 2000$, 1600$))                                                                                                                                                                    

conn.commit ()
