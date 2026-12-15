
class Book:

    def __init__(
        self,
        book_id=None,
        title=None,
        isbn=None,
        author_id=None,
        category_id=None,
        price=0.0,
        quantity=0
    ):

        self.book_id = book_id
        self.title = title
        self.isbn = isbn
        self.author_id = author_id
        self.category_id = category_id
        self.price = price
        self.quantity = quantity
