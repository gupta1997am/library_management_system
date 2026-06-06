from collections import Counter
from copy import copy, deepcopy
from datetime import datetime, timedelta

class BookNotFoundError(Exception):
    pass

class DuplicateBookIDError(Exception):
    pass

class ProtectedBookError(Exception):
    pass

# Book Class
class Book:
    def __init__(self, book_id, title, author, genre):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.genre = genre

        self.available = True

        self.borrow_history = []
        self.borrow_count = 0

        self.current_borrower = None
        self.issue_date = None
        self.due_date = None

    def borrow(self, borrower):

        if not self.available:
            print("Book is already issued.")
            return

        self.available = False
        self.current_borrower = borrower
        self.borrow_history.append(borrower)
        self.borrow_count += 1
        self.issue_date = datetime.now()
        self.due_date = self.issue_date + timedelta(days=14)

        print(f"'{self.title}' issued to {borrower}")
        print(f"Due Date: "
            f"{self.due_date.strftime('%d-%m-%Y')}")

    def return_book(self):
        self.available = True
        self.current_borrower = None
        self.issue_date = None
        self.due_date = None
        print(f"'{self.title}' returned successfully.")

    def __str__(self):
        status = "Available" if self.available else "Issued"
        return (f"{self.book_id:<8}"
                f"{self.title:<25}"
                f"{self.author:<20}"
                f"{self.genre:<20}"
                f"{status}")
    
# Protected Book Class
class ProtectedBook(Book):
    def borrow(self, borrower):
        raise ProtectedBookError(f"'{self.title}' cannot be issued.")

    def modify(self):
        print(f"'{self.title}' cannot be modified.")

# Library Class
class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        for existing in self.books:
            if existing.book_id == book.book_id:
                raise DuplicateBookIDError("Book ID already exists.")
        self.books.append(book)
        print("Book added successfully.")

    def display_books(self):
        if not self.books:
            print("No books available.")
            return
        
        print("\n" + "-" * 90)

        print(f"{'ID':<8}"
              f"{'TITLE':<25}"
              f"{'AUTHOR':<20}"
              f"{'GENRE':<20}"
              f"{'STATUS'}")

        print("-" * 90)

        for book in self.books:
            print(book)

    def search_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        raise BookNotFoundError(f"'{title}' not found.")
    
    def partial_search(self, keyword):
        result = []
        for book in self.books:
            if keyword.lower() in book.title.lower():
                result.append(book)
        return result
    
    def issue_book(self, title, borrower):
        try:
            book = self.search_book(title)
            if book:
                book.borrow(borrower)
        except (BookNotFoundError,ProtectedBookError) as e:
            print(e)
    
    def return_book(self, title):
        book = self.search_book(title)
        if book:
            book.return_book()
        else:
            print("Book title not found.")

    def borrow_history(self, title):
        book = self.search_book(title)

        if not book:
            print("Book title not found.")
            return
        print("\nBorrow History")

        if len(book.borrow_history) == 0:
            print("No history available.")
        else:
            for borrower in book.borrow_history:
                print(borrower)

    def most_common_genre(self):
        if not self.books:
            print("No books available.")
            return
        genres = [book.genre for book in self.books]
        counter = Counter(genres)
        genre, count = counter.most_common(1)[0]
        print(f"Most Common Genre: {genre}")
        print(f"Number of Books: {count}")

    def most_borrowed_book(self):
        if not self.books:
            print("No books available.")
            return

        book = max(self.books, key=lambda b: b.borrow_count)
        print(f"Most Borrowed Book: {book.title}")
        print(f"Borrow Count: {book.borrow_count}")

    def check_overdue_books(self):

        current_date = datetime.now()
        found = False
        print("\n===== OVERDUE BOOKS =====")
        for book in self.books:
            if (not book.available
                and book.due_date
                and current_date > book.due_date
            ):
                found = True

                overdue_days = (current_date - book.due_date).days
                print(f"Title: {book.title}")

                print(f"Borrower: "
                    f"{book.current_borrower}")

                print(f"Due Date: "
                    f"{book.due_date.strftime('%d-%m-%Y')}")

                print(f"Overdue By: "
                    f"{overdue_days} day(s)")
                print("-" * 40)

        if not found:
            print("No overdue books found.")

    def copy_demo(self):
        if not self.books:
            print("Add books first.")
            return

        print("\n===== SHALLOW COPY =====")
        shallow = copy(self.books)
        shallow[0].title = "Changed by Shallow"

        print("Original Book Title:")
        print(self.books[0].title)

        print("\n===== DEEP COPY =====")
        deep = deepcopy(self.books)
        deep[0].title = "Changed by Deep"

        print("Original Book Title:")
        print(self.books[0].title)

# User input function

def create_book():
    while True:
        try:
            book_id = int(input("Enter Book ID: "))
            break
        except ValueError:
            print("Book ID must be an integer.")
    while True:
        title = input("Enter Title: ").strip
        if title:
            break
        print("Title can not be empty")
    author = input("Enter Author: ")
    genre = input("Enter Genre: ")
    print("\nBook Type")
    print("1. Normal Book")
    print("2. Rare Book")
    print("3. Reference Only Book")

    choice = input("Enter choice: ")

    if choice == "2":
        return ProtectedBook(book_id,title,author,"Rare")

    elif choice == "3":
        return ProtectedBook(book_id,title,author,"Reference Only")

    else:
        return Book(book_id,title,author,genre)
    
# Main Program
library = Library()

while True:

    print("\n")
    print("=" * 50)
    print("LIBRARY MANAGEMENT SYSTEM")
    print("=" * 50)

    print("1. Add Book")
    print("2. Display Books")
    print("3. Search Book")
    print("4. Partial Title Search")
    print("5. Issue Book")
    print("6. Return Book")
    print("7. Borrow History")
    print("8. Genre Analysis")
    print("9. Most Borrowed Book")
    print("10. Check Overdue Books")
    print("11. Copy Demonstration")
    print("12. Exit")

    choice = input("\nEnter Choice: ")

    if choice == "1":
        try:
            book = create_book()
            library.add_book(book)
        except DuplicateBookIDError as e:
            print(e)

    elif choice == "2":
        library.display_books()

    elif choice == "3":
        title = input("Enter title: ")
        book = library.search_book(title)
        if book:
            print(book)
        else:
            print("Book title not found.")

    elif choice == "4":
        keyword = input("Enter keyword: ")
        books = library.partial_search(keyword)

        if books:
            print("\nMatching Books:\n")
            for book in books:
                print(book)
        else:
            print("No matching books found.")

    elif choice == "5":
        title = input("Enter title: ")

        borrower = input("Enter borrower name: ")
        library.issue_book(title,borrower)

    elif choice == "6":
        title = input("Enter title: ")
        library.return_book(title)

    elif choice == "7":
        title = input("Enter title: ")
        library.borrow_history(title)

    elif choice == "8":
        library.most_common_genre()

    elif choice == "9":
        library.most_borrowed_book()

    elif choice == "10":
        library.check_overdue_books()

    elif choice == "11":
        library.copy_demo()

    elif choice == "12":
        print("Exiting Program...")
        break

    else:
        print("Invalid Choice.")