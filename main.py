from book import Book

books = []

def add_book():
    book_id = input("Book ID: ")
    title = input("Title: ")
    author = input("Author: ")
    year = int(input("Year: "))

    if any(b.book_id == book_id for b in books):
        print("This ID already exists!")
        return
    if not 1000 <= year <= 2026:
        print("Invalid year!")
        return

    books.append(Book(book_id, title, author, year))
    print("Book added successfully!")

def show_books():
    if not books:
        print("Library is empty!")
        return
    for book in books:
        print(book.display())

def count_books():
    print(f"Total books: {len(books)}")

def search_book():
    query = input("Enter Book ID or Title: ").lower()
    found = False
    for book in books:
        if book.book_id.lower() == query or query in book.title.lower():
            print(book.display())
            found = True
    if not found:
        print("Book not found!")

def borrow_book():
    book_id = input("Enter Book ID to borrow: ")
    for book in books:
        if book.book_id == book_id:
            if book.is_available:
                book.is_available = False
                print("Book borrowed successfully!")
            else:
                print("Book is already borrowed!")
            return
    print("Book not found!")

def menu():
    while True:
        print("\n===== ONLINE LIBRARY SYSTEM =====")
        print("1. Add book")
        print("2. Show books")
        print("3. Search book")
        print("4. Borrow book")
        print("5. Count books")
        print("0. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            show_books()
        elif choice == "3":
            search_book()
        elif choice == "4":
            borrow_book()
        elif choice == "5":
            count_books()
        elif choice == "0":
            print("Program finished.")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    menu()