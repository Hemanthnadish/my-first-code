class lib:
    
    
    def __init__(self,books):
         self.books=books
         
    def list_book(self):
        
        print("Available books:")
        for book in self.books:
            print(book)
        

    def get_book(self,search):
    
        if search in self.books:
            print("The book was found and issued")
            self.books.remove(search)
        else:
            print("The book was not found")

    def return_book(self,add):
       
        self.books.append(add)
        print("Book returned successfully")
        
books = ["c++", "python", "java", "ruby", "sql"]
o=lib(books)
while True:

    ch = int(input("Enter your choice: "))

    if ch == 1:
       o. list_book()
    elif ch == 2:
        search = input("Enter the name of the book: ")
        o.get_book(search)
    elif ch == 3:
        add = input("Enter the name of the book to return: ")
        o.return_book(add)
    elif ch == 4:
        print("End!!!!!!")
        break
    else:
        print("Invalid choice")
