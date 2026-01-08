import sqlite3
con=sqlite3.connect("inventory.db")
print("Database was created")
cursor=con.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS billing(
               id INTEGER PRIMARYKEY,
               item_name TEXT,
               price INTEGER)""")
con.commit()
print("Table was created")
cursor.execute(
    "INSERT INTO billing (id,item_name,price) value 
)