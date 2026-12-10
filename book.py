class Book:
    def __init__(self, book_id, title, author, year):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.year = year
        self.is_available = True

    def display(self):
        status = "Available" if self.is_available else "Borrowed"
        return (
            f"ID: {self.book_id}, "
            f"Title: {self.title}, "
            f"Author: {self.author}, "
            f"Year: {self.year}, "
            f"Status: {status}"
        )