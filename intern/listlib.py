lib = ["c++", "python", "java", "ruby", "sql"]

def list_book():
    print("Available books:", lib)

def get_book():
    search = input("Enter the name of the book: ")
    if search in lib:
        print("The book was found and issued")
        lib.remove(search)
    else:
        print("The book was not found")

def return_book():
    add = input("Enter the name of the book to return: ")
    lib.append(add)
    print("Book returned successfully")

while True:

    ch = int(input("Enter your choice: "))

    if ch == 1:
        list_book()
    elif ch == 2:
        get_book()
    elif ch == 3:
        return_book()
    
       
    else:
        print("End!!!!!!")
        quit()