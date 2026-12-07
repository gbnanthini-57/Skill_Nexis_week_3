from datetime import datetime, timedelta


class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_issued = False
        self.due_date = None

    def __str__(self):
        status = f"Issued (due {self.due_date})" if self.is_issued else "Available"
        return f"{self.book_id:<8}{self.title:<28}{self.author:<20}{status}"


class Library:
    LOAN_DAYS = 14

    def __init__(self):
        self.books = {}  # {book_id: Book}

    def add_book(self, book_id, title, author):
        if book_id in self.books:
            print("A book with this ID already exists.")
            return
        self.books[book_id] = Book(book_id, title, author)
        print(f"Book '{title}' added.")

    def remove_book(self, book_id):
        book = self.books.get(book_id)
        if book is None:
            print("Book not found.")
        elif book.is_issued:
            print("Cannot remove a book that is currently issued.")
        else:
            del self.books[book_id]
            print("Book removed.")

    def issue_book(self, book_id):
        book = self.books.get(book_id)
        if book is None:
            print("Book not found.")
        elif book.is_issued:
            print("Book is already issued.")
        else:
            book.is_issued = True
            book.due_date = (datetime.now() + timedelta(days=self.LOAN_DAYS)).strftime("%d-%m-%Y")
            print(f"Book issued. Due date: {book.due_date}")

    def return_book(self, book_id):
        book = self.books.get(book_id)
        if book is None:
            print("Book not found.")
        elif not book.is_issued:
            print("This book was not issued.")
        else:
            book.is_issued = False
            book.due_date = None
            print("Book returned. Thank you!")

    def display_books(self):
        if not self.books:
            print("No books in the library.")
            return
        print(f"\n{'ID':<8}{'Title':<28}{'Author':<20}Status")
        print("-" * 75)
        for book in self.books.values():
            print(book)


def main():
    library = Library()
    # Sample data
    library.add_book("B1", "Python Crash Course", "Eric Matthes")
    library.add_book("B2", "Clean Code", "Robert Martin")

    while True:
        print("\n===== LIBRARY MENU =====")
        print("1. Add Book\n2. Remove Book\n3. Issue Book\n4. Return Book\n5. Display Books\n6. Exit")
        choice = input("Choose an option (1-6): ")

        if choice == "1":
            library.add_book(input("Book ID: "), input("Title: "), input("Author: "))
        elif choice == "2":
            library.remove_book(input("Book ID to remove: "))
        elif choice == "3":
            library.issue_book(input("Book ID to issue: "))
        elif choice == "4":
            library.return_book(input("Book ID to return: "))
        elif choice == "5":
            library.display_books()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
