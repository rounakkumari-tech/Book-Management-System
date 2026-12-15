from config.db_connection import DBConnection

connection = DBConnection.get_connection()

if connection:
    print("Connection test successful!")

    connection.close()
    print("Database connection closed.")
else:
    print("Connection test failed!")



from model.book import Book
from model.author import Author
from model.category import Category
from model.member import Member
from model.book_issue import BookIssue


book = Book(
    book_id=1,
    title="Python Basics",
    price=450,
    quantity=10
)

author = Author(
    author_id=1,
    author_name="John Smith",
    country="India"
)

print("Book:", book.title)
print("Price:", book.price)
print("Quantity:", book.quantity)

print("Author:", author.author_name)


from model.book import Book
from dao.book_dao import BookDAO


book = Book(
    title="Python Basics",
    isbn="ISBN001",
    author_id=1,
    category_id=1,
    price=450,
    quantity=10
)

book_id = BookDAO.add_book(book)

print("Inserted Book ID:", book_id)

if book_id:
    books = BookDAO.get_all_books()

    for b in books:
        print(
            b.book_id,
            b.title,
            b.price,
            b.quantity
        )

    found_book = BookDAO.get_book_by_id(book_id)

    if found_book:
        print("Book found:", found_book.title)

    results = BookDAO.search_book("Python")

    for b in results:
        print("Search result:", b.title)

# UPDATE BOOK

book_to_update = BookDAO.get_book_by_id(2)

if book_to_update:

    book_to_update.title = "Advanced Python"
    book_to_update.price = 650
    book_to_update.quantity = 20

    result = BookDAO.update_book(book_to_update)

    if result:
        print("Book updated successfully!")
    else:
        print("Book update failed!")

# DELETE BOOK

result = BookDAO.delete_book(2)

if result:
    print("Book deleted successfully!")
else:
    print("Book deletion failed!")   



# from model.book import Book
