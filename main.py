import json
import os

class Book:
    def __init__(self, book_id, title, author, issued=False):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.issued = issued

    def to_dict(self):
        return {
            "id": self.book_id,
            "title": self.title,
            "author": self.author,
            "issued": self.issued
        }

class Library:
    def __init__(self, filename="books.json"):
        self.filename = filename
        self.books = {}
        self.load()

    def load(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                data = json.load(f)

                self.books = {
                    b["id"]: Book(
                        b["id"],
                        b["title"],
                        b["author"],
                        b["issued"]
                    )
                    for b in data
                }

    def save(self):
        with open(self.filename, "w") as f:
            json.dump(
                [b.to_dict() for b in self.books.values()],
                f,
                indent=4
            )

    def add_book(self):
        book_id = input("Book ID: ")

        if book_id in self.books:
            print("Book ID exists")
            return

        title = input("Title: ")
        author = input("Author: ")

        self.books[book_id] = Book(book_id, title, author)

        self.save()
        print("Book added")

    def search(self):
        keyword = input("Search: ").lower()

        for b in self.books.values():
            if keyword in b.title.lower() or keyword in b.author.lower():
                print(
                    b.book_id,
                    b.title,
                    b.author,
                    "Issued" if b.issued else "Available"
                )

    def issue_book(self):
        book_id = input("Book ID: ")

        if book_id in self.books and not self.books[book_id].issued:
            self.books[book_id].issued = True
            self.save()
            print("Book issued")
        else:
            print("Cannot issue")

    def return_book(self):
        book_id = input("Book ID: ")

        if book_id in self.books and self.books[book_id].issued:
            self.books[book_id].issued = False
            self.save()
            print("Book returned")
        else:
            print("Cannot return")

    def report(self):
        total = len(self.books)
        issued = sum(b.issued for b in self.books.values())

        print("Total Books:", total)
        print("Issued Books:", issued)
        print("Available Books:", total - issued)

library = Library()

while True:
    print("\n1.Add 2.Search 3.Issue 4.Return 5.Report 6.Exit")
    choice = input("Choice: ")

    if choice == "1":
        library.add_book()
    elif choice == "2":
        library.search()
    elif choice == "3":
        library.issue_book()
    elif choice == "4":
        library.return_book()
    elif choice == "5":
        library.report()
    elif choice == "6":
        break
    else:
        print("Invalid choice")