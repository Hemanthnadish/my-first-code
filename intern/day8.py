import sqlite3

con = sqlite3.connect("ex.db")
cursor = con.cursor()

# CREATE TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS BOOK (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    book_name TEXT,
    price INTEGER
)
""")
con.commit()

def insert_books(book_name, price):
    qry = "INSERT INTO BOOK (book_name, price) VALUES (?, ?);"
    cursor.execute(qry, (book_name, price))
    con.commit()
    print("Book inserted successfully")

def update(book_name, price, id):
    qry = "UPDATE BOOK SET book_name=?, price=? WHERE id=?;"
    cursor.execute(qry, (book_name, price, id))
    con.commit()
    print("Book updated successfully")

def delet(id):
    qry = "DELETE FROM BOOK WHERE id=?;"
    cursor.execute(qry, (id,))
    con.commit()
    print("Book deleted successfully")

def select():
    qry = "SELECT * FROM BOOK;"
    cursor.execute(qry)
    rows = cursor.fetchall()
    for row in rows:
        print(row)

while True:
    print("\n1.Insert  2.Update  3.Delete  4.View  5.Exit")
    ch = int(input("Enter your choice: "))

    if ch == 1:
        book_name = input("Enter the name of the book: ")
        price = int(input("Enter the price of the book: "))
        insert_books(book_name, price)

    elif ch == 2:
        id = int(input("Enter the id number: "))
        book_name = input("Enter the name of the book: ")
        price = int(input("Enter the price of the book: "))
        update(book_name, price, id)

    elif ch == 3:
        id = int(input("Enter the id number: "))
        delet(id)

    elif ch == 4:
        select()

    elif ch == 5:
        print("Program exited")
        break

    else:
        print("Invalid choice")
