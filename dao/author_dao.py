
from config.db_connection import DBConnection
from model.author import Author


class AuthorDAO:

    @staticmethod
    def add_author(author):

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                INSERT INTO authors (author_name, country)
                VALUES (%s, %s)
            """

            cursor.execute(
                query,
                (author.author_name, author.country)
            )

            connection.commit()

            return cursor.lastrowid

        except Exception as e:
            connection.rollback()
            raise RuntimeError(f"Unable to add author: {e}")

        finally:
            if cursor:
                cursor.close()
            connection.close()

    @staticmethod
    def get_all_authors():

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT *
                FROM authors
                ORDER BY author_id DESC
            """

            cursor.execute(query)

            records = cursor.fetchall()

            authors = []

            for record in records:
                authors.append(Author(**record))

            return authors

        except Exception as e:
            raise RuntimeError(f"Unable to fetch authors: {e}")

        finally:
            if cursor:
                cursor.close()
            connection.close()

    @staticmethod
    def get_author_by_id(author_id):

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT *
                FROM authors
                WHERE author_id = %s
            """

            cursor.execute(query, (author_id,))

            record = cursor.fetchone()

            if record:
                return Author(**record)

            return None

        finally:
            if cursor:
                cursor.close()
            connection.close()

    @staticmethod
    def update_author(author):

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                UPDATE authors
                SET author_name = %s,
                    country = %s
                WHERE author_id = %s
            """

            cursor.execute(
                query,
                (
                    author.author_name,
                    author.country,
                    author.author_id
                )
            )

            connection.commit()

            return cursor.rowcount > 0

        except Exception as e:
            connection.rollback()
            raise RuntimeError(f"Unable to update author: {e}")

        finally:
            if cursor:
                cursor.close()
            connection.close()

    @staticmethod
    def delete_author(author_id):

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                DELETE FROM authors
                WHERE author_id = %s
            """

            cursor.execute(query, (author_id,))

            connection.commit()

            return cursor.rowcount > 0

        except Exception as e:
            connection.rollback()
            raise RuntimeError(f"Unable to delete author: {e}")

        finally:
            if cursor:
                cursor.close()
            connection.close()

    @staticmethod
    def search_authors(keyword):

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT *
                FROM authors
                WHERE author_name LIKE %s
                   OR country LIKE %s
                ORDER BY author_id DESC
            """

            search_value = f"%{keyword}%"

            cursor.execute(
                query,
                (search_value, search_value)
            )

            records = cursor.fetchall()

            return [Author(**record) for record in records]

        finally:
            if cursor:
                cursor.close()
            connection.close()
