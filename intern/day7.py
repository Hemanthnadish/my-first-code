import sqlite3
con=sqlite3.connect("sns.db")
print("database created")
#creating table
cursor = con.cursor()
cursor.execute(""" CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    marks INTEGER)""")
con.commit()
print("table created")
#create table
cursor.execute(
    "INSERT INTO students (name, marks) VALUES (?, ?)",
    ("ANU", 20)
)
con.commit()
print("DATA INSERTED")
#table
cursor.execute("select*from students")
rows=cursor.fetchall()
for row in rows:
    print(row)
