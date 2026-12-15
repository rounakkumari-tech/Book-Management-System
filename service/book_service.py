
from dao.book_dao import BookDAO


class BookService:

    @staticmethod
    def validate_book(book):

        if not book.title or not book.title.strip():
            raise ValueError("Book title cannot be empty")

        if not book.isbn or not book.isbn.strip():
            raise ValueError("ISBN cannot be empty")

        if book.author_id is None or book.author_id <= 0:
            raise ValueError("Please select a valid author")

        if book.category_id is None or book.category_id <= 0:
            raise ValueError("Please select a valid category")

        if book.price is None or book.price < 0:
            raise ValueError("Price cannot be negative")

        if book.quantity is None or book.quantity < 0:
            raise ValueError("Quantity cannot be negative")

    @staticmethod
    def add_book(book):

        BookService.validate_book(book)

        if BookDAO.is_isbn_exists(book.isbn):
            raise ValueError("This ISBN already exists")

        return BookDAO.add_book(book)

    @staticmethod
    def update_book(book):

        if not book.book_id or book.book_id <= 0:
            raise ValueError("Invalid book ID")

        BookService.validate_book(book)

        if BookDAO.is_isbn_exists(
            book.isbn,
            book.book_id
        ):
            raise ValueError("This ISBN belongs to another book")

        return BookDAO.update_book(book)

    @staticmethod
    def delete_book(book_id):

        if book_id is None or book_id <= 0:
            raise ValueError("Invalid book ID")

        return BookDAO.delete_book(book_id)

    @staticmethod
    def get_all_books():

        return BookDAO.get_all_books()

    @staticmethod
    def get_book_by_id(book_id):

        return BookDAO.get_book_by_id(book_id)

    @staticmethod
    def search_book(keyword):

        if not keyword or not keyword.strip():
            raise ValueError("Search keyword cannot be empty")

        return BookDAO.search_book(keyword)
