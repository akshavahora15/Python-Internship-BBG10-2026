class Book:
    def __init__(self, book_id, title, author, is_available=True):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_available = is_available

class Library:
    def __init__(self):
        self.books = []

    def search_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None

    def add_book(self, book):
        if self.search_book(book.book_id) is not None:
            print("Error: Book ID already exists!")
            return

        self.books.append(book)
        print("\nBook added successfully!")

    def view_books(self):
        if not self.books:
            print("\nNo books available in library.")
            return

        print("\n========== BOOK LIST ==========")
        for book in self.books:
            status = "Available" if book.is_available else "Issued"
            print(f"\nBook ID: {book.book_id}")
            print(f"Title: {book.title}")
            print(f"Author: {book.author}")
            print(f"Status: {status}")
            print("\n-------------------------------")

    def issue_book(self, book_id):
        book = self.search_book(book_id)
        if book is None:
            print("Error: Book not found!")
            return

        if not book.is_available:
            print("Sorry! This book is already issued.")
            return

        book.is_available = False
        print("Book issued successfully!")

    def return_book(self, book_id):
        book = self.search_book(book_id)
        if book is None:
            print("Error: Book not found!")
            return

        if book.is_available:
            print("This book is already available. No need to return.")
            return

        book.is_available = True
        print("Book returned successfully!")

    def display_search_book(self, book_id):
        book = self.search_book(book_id)
        if book is None:
            print("Error: Book not found!")
            return

        status = "Available" if book.is_available else "Issued"
        print("\nBook Found!")
        print(f"\nBook ID: {book.book_id}")
        print(f"Title: {book.title}")
        print(f"Author: {book.author}")
        print(f"Status: {status}")

def main():
    library = Library()

    while True:
        print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")
        print("1. Add Book")
        print("2. View All Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Exit")

        try:
            choice = int(input("\nEnter your choice: "))
        except ValueError:
            print("Invalid input! Please enter a number.")
            continue

        if choice == 1:
            try:
                book_id = int(input("\nEnter Book ID: "))
            except ValueError:
                print("Invalid Book ID! Please enter a number.")
                continue
            title = input("Enter Book Title: ")
            author = input("Enter Author Name: ")
            book = Book(book_id, title, author)
            library.add_book(book)

        elif choice == 2:
            library.view_books()

        elif choice == 3:
            try:
                book_id = int(input("\nEnter Book ID: "))
            except ValueError:
                print("Invalid Book ID! Please enter a number.")
                continue
            library.display_search_book(book_id)

        elif choice == 4:
            try:
                book_id = int(input("\nEnter Book ID: "))
            except ValueError:
                print("Invalid Book ID! Please enter a number.")
                continue
            library.issue_book(book_id)

        elif choice == 5:
            try:
                book_id = int(input("\nEnter Book ID: "))
            except ValueError:
                print("Invalid Book ID! Please enter a number.")
                continue
            library.return_book(book_id)

        elif choice == 6:
            print("\nThank you! Exiting...")
            break

        else:
            print("Invalid choice! Please select 1 to 6.")

if __name__ == "__main__":
    main()