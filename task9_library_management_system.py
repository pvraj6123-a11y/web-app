def show_menu():
    print("\nLibrary Management System")
    print("1. Add book")
    print("2. View all books")
    print("3. Search book")
    print("4. Issue book")
    print("5. Return book")
    print("6. Delete book")
    print("7. Exit")


def add_book(library):
    book_id = input("Enter book id: ").strip()
    if not book_id:
        print("Book id cannot be empty")
        return
    if book_id in library:
        print("Book id already exists")
        return

    title = input("Enter title: ").strip()
    author = input("Enter author: ").strip()

    library[book_id] = {
        "title": title,
        "author": author,
        "available": True,
        "issued_to": None,
    }
    print("Book added")


def view_books(library):
    if not library:
        print("No books in library")
        return

    for book_id, info in library.items():
        status = "Available" if info["available"] else f"Issued to {info['issued_to']}"
        print(f"{book_id}: {info['title']} by {info['author']} - {status}")


def search_book(library):
    query = input("Enter title/author to search: ").strip().lower()
    if not query:
        print("Search query cannot be empty")
        return

    found = False
    for book_id, info in library.items():
        if query in info["title"].lower() or query in info["author"].lower():
            status = "Available" if info["available"] else f"Issued to {info['issued_to']}"
            print(f"{book_id}: {info['title']} by {info['author']} - {status}")
            found = True

    if not found:
        print("No matching books found")


def issue_book(library):
    book_id = input("Enter book id to issue: ").strip()
    if book_id not in library:
        print("Book not found")
        return

    if not library[book_id]["available"]:
        print("Book is already issued")
        return

    name = input("Enter student/member name: ").strip()
    if not name:
        print("Name cannot be empty")
        return

    library[book_id]["available"] = False
    library[book_id]["issued_to"] = name
    print("Book issued")


def return_book(library):
    book_id = input("Enter book id to return: ").strip()
    if book_id not in library:
        print("Book not found")
        return

    if library[book_id]["available"]:
        print("Book is already marked as available")
        return

    library[book_id]["available"] = True
    library[book_id]["issued_to"] = None
    print("Book returned")


def delete_book(library):
    book_id = input("Enter book id to delete: ").strip()
    if book_id not in library:
        print("Book not found")
        return

    if not library[book_id]["available"]:
        print("Cannot delete an issued book")
        return

    del library[book_id]
    print("Book deleted")


def main():
    library = {}

    while True:
        show_menu()
        choice = input("Enter choice: ").strip()

        if choice == "1":
            add_book(library)
        elif choice == "2":
            view_books(library)
        elif choice == "3":
            search_book(library)
        elif choice == "4":
            issue_book(library)
        elif choice == "5":
            return_book(library)
        elif choice == "6":
            delete_book(library)
        elif choice == "7":
            print("Goodbye")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
