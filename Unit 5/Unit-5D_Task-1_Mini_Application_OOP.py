class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(book, "added successfully")

    def display_books(self):
        print("Available Books:")
        for book in self.books:
            print(book)

    def issue_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print(book, "issued successfully")
        else:
            print("Book not available")

class Student:
    def __init__(self, name):
        self.name = name

    def display(self):
        print("Student Name:", self.name)


lib = Library()
s = Student("Vineetha")

s.display()
lib.add_book("Python")
lib.add_book("Java")
lib.display_books()
lib.issue_book("Python")
lib.display_books()
