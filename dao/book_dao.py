
from config.db_connection import DBConnection
from model.book import Book

import mysql.connector


class BookDAO:

    @staticmethod
    def add_book(book):

        connection = DBConnection.get_connection()

        if connection is None:
            print("Database connection failed!")
            return None

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                INSERT INTO books
                (title, isbn, author_id, category_id, price, quantity)
                VALUES (%s, %s, %s, %s, %s, %s)
            """

            values = (
            book.title,
            book.isbn,
            book.author_id,
            book.category_id,
            book.price,
            book.quantity
            )
    
            cursor.execute(query, values)
            connection.commit()

            print("Book inserted successfully!")
            return cursor.lastrowid

        except mysql.connector.Error as e:
            connection.rollback()
            print("MYSQL ERROR:", e)
            raise

        except Exception as e:
            connection.rollback()
            print("GENERAL ERROR:", e)
            raise

        finally:
            if cursor:
                cursor.close()

            connection.close()


    @staticmethod
    def get_all_books():

        connection = DBConnection.get_connection()

        if connection is None:
            return []

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            query = "SELECT * FROM books"

            cursor.execute(query)

            records = cursor.fetchall()

            books = []

            for record in records:
                book = Book(**record)
                books.append(book)

            return books

        except mysql.connector.Error as e:

            print("Error fetching books:", e)
            return []

        finally:

            if cursor:
                cursor.close()

            connection.close()
    @staticmethod
    def get_book_by_id(book_id):

        connection = DBConnection.get_connection()

        if connection is None:
            return None

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT * FROM books
                WHERE book_id = %s
            """

            cursor.execute(query, (book_id,))

            record = cursor.fetchone()

            if record:
                return Book(**record)

            return None

        except mysql.connector.Error as e:

            print("Error fetching book:", e)
            return None

        finally:

            if cursor:
                cursor.close()

            connection.close()

    @staticmethod
    def update_book(book):

        connection = DBConnection.get_connection()

        if connection is None:
            return False

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                UPDATE books
                SET title = %s,
                    isbn = %s,
                    author_id = %s,
                    category_id = %s,
                    price = %s,
                    quantity = %s
                WHERE book_id = %s
            """

            values = (
                book.title,
                book.isbn,
                book.author_id,
                book.category_id,
                book.price,
                book.quantity,
                book.book_id
            )

            cursor.execute(query, values)

            connection.commit()

            return cursor.rowcount > 0

        except mysql.connector.Error as e:

            connection.rollback()
            print("Error updating book:", e)
            return False

        finally:

            if cursor:
                cursor.close()

            connection.close()

    @staticmethod
    def delete_book(book_id):

        connection = DBConnection.get_connection()

        if connection is None:
            return False

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                DELETE FROM books
                WHERE book_id = %s
            """

            cursor.execute(query, (book_id,))

            connection.commit()

            return cursor.rowcount > 0

        except mysql.connector.Error as e:

            connection.rollback()
            print("Error deleting book:", e)
            return False

        finally:

            if cursor:
                cursor.close()

            connection.close()

    @staticmethod
    def search_book(keyword):

        connection = DBConnection.get_connection()

        if connection is None:
            return []

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT * FROM books
                WHERE title LIKE %s
            """

            cursor.execute(query, (f"%{keyword}%",))

            records = cursor.fetchall()

            books = []

            for record in records:
                books.append(Book(**record))

            return books

        except mysql.connector.Error as e:

            print("Error searching books:", e)
            return []

        finally:

            if cursor:
                cursor.close()

            connection.close()

    
    @staticmethod
    def is_isbn_exists(isbn, exclude_book_id=None):

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:
            cursor = connection.cursor()

            if exclude_book_id is None:

                query = """
                    SELECT COUNT(*)
                    FROM books
                    WHERE isbn = %s
                """

                cursor.execute(query, (isbn,))

            else:

                query = """
                    SELECT COUNT(*)
                    FROM books
                    WHERE isbn = %s
                    AND book_id != %s
                """

                cursor.execute(
                    query,
                    (isbn, exclude_book_id)
                )

            result = cursor.fetchone()

            return result[0] > 0

        finally:

            if cursor:
                cursor.close()

            connection.close()
        
