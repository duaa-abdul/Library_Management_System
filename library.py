books = []
issued_books = []


# Load Books From File
def load_books():

    try:

        file = open("books.txt", "r")

        for line in file:

            data = line.strip().split(",")

            if len(data) == 4:

                book = {
                    "id": data[0],
                    "name": data[1],
                    "author": data[2],
                    "quantity": int(data[3])
                }

                books.append(book)

        file.close()

    except:
        print("No previous data found")


# Save Books To File
def save_books():

    file = open("books.txt", "w")

    for book in books:

        line = f"{book['id']},{book['name']},{book['author']},{book['quantity']}\n"

        file.write(line)

    file.close()


# Add Book
def add_book():

    try:

        book_id = input("Enter Book ID: ")
        name = input("Enter Book Name: ")
        author = input("Enter Author Name: ")
        quantity = int(input("Enter Quantity: "))

        book = {
            "id": book_id,
            "name": name,
            "author": author,
            "quantity": quantity
        }

        books.append(book)

        save_books()

        print("Book Added Successfully")

    except:
        print("Invalid Input")


# Display All Books
def display_books():

    if len(books) == 0:

        print("No Books Available")

    else:

        print("\n===== All Books =====")

        for book in books:

            print("-------------------")
            print("Book ID:", book["id"])
            print("Book Name:", book["name"])
            print("Author:", book["author"])
            print("Quantity:", book["quantity"])


# Search Book
def search_book():

    search = input("Enter Book Name or Author: ").lower()

    found = False

    for book in books:

        if (search in book["name"].lower() or
                search in book["author"].lower()):

            print("\nBook Found")
            print("Book ID:", book["id"])
            print("Book Name:", book["name"])
            print("Author:", book["author"])
            print("Quantity:", book["quantity"])

            found = True

    if found == False:
        print("Book Not Found")


# Issue Book
def issue_book():

    book_id = input("Enter Book ID: ")
    student = input("Enter Student Name: ")

    for book in books:

        if book["id"] == book_id:

            if book["quantity"] > 0:

                book["quantity"] -= 1

                issued_books.append({
                    "student": student,
                    "book_id": book_id
                })

                save_books()

                print("Book Issued Successfully")

            else:
                print("Book Not Available")

            return

    print("Book ID Not Found")


# Return Book
def return_book():

    book_id = input("Enter Book ID: ")

    for book in books:

        if book["id"] == book_id:

            book["quantity"] += 1

            save_books()

            print("Book Returned Successfully")

            return

    print("Book Not Found")


# Reports
def reports():

    total_books = len(books)

    issued = len(issued_books)

    available = 0

    for book in books:
        available += book["quantity"]

    print("\n===== Reports =====")
    print("Total Books:", total_books)
    print("Issued Books:", issued)
    print("Available Quantity:", available)


# Load Data
load_books()


# Main Program
while True:

    print("\n===== Library Management System =====")

    print("1. Add Book")
    print("2. Display Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Reports")
    print("7. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        display_books()

    elif choice == "3":
        search_book()

    elif choice == "4":
        issue_book()

    elif choice == "5":
        return_book()

    elif choice == "6":
        reports()

    elif choice == "7":

        print("Program Closed")
        break

    else:
        print("Invalid Choice")