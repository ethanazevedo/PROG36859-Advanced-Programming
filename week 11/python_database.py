# SQLite
# - lightweight database, no server, db as a local file on disk
# - for small applications, limited resource, embedded systems, mobile phones

from dataclasses import dataclass

@dataclass 
class Product:
  name: str = 'N/A'
  price: float = 0.0
  quantity: int = 0
  pid: int = 0

products = [
  Product('Laptop', 123.45, 10),
  Product('Phone', 234.56, 20),
  Product('Mouse', 45.67, 100)
]

import sqlite3 

conn = sqlite3.connect('products.db')
cur = conn.cursor()

sql = '''
CREATE TABLE IF NOT EXISTS products (
  pid INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  price REAL NOT NULL,
  quantity INTEGER NOT NULL
)
'''
cur.execute(sql)
conn.commit()

sql = 'DELETE FROM products'
cur.execute(sql)

# Prepared/Parameterized statement (with ?)
# - safer, prevent from SQL injection (user data used as arguments)
# - performance is better
sql = '''INSERT INTO products (name, price, quantity) VALUES (?, ?, ?)'''
for prod in products:
  cur.execute(sql, (prod.name, prod.price, prod.quantity)) # arguments in tuple
conn.commit()

sql = '''SELECT * FROM products'''
cur.execute(sql)
rows = cur.fetchall()
print(rows) # list of tuples
prod_db = [ Product(r[1], r[2], r[3], r[0]) for r in rows]
print(prod_db)

sql = '''SELECT * FROM products WHERE price < ? AND price > ?'''
cur.execute(sql, (200, 10))
rows1 = cur.fetchall()
print(rows1)

sql = 'SELECT * FROM products WHERE pid = ?'
cur.execute(sql, (rows[0][0], ))
row = cur.fetchone() # a tuple
print(row) # (4, 'Laptop', 123.45, 10)

sql = '''UPDATE products SET name = ?, quantity = ? WHERE pid = ?'''
cur.execute(sql, (row[1].upper(), row[3] - 1, row[0]))
conn.commit()

print('Rows:', rows)
sql = '''DELETE FROM products WHERE pid = ?'''
cur.execute(sql, (rows[2][0], ))
conn.commit()
print(cur.rowcount) # how many records deleted

'DROP TABLE products'
conn.commit()

