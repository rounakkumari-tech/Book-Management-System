
from config.db_connection import DBConnection


class DashboardDAO:

    @staticmethod
    def get_dashboard_stats():

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:

            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT

                    (SELECT COUNT(*)
                     FROM books) AS total_books,

                    (SELECT COUNT(*)
                     FROM authors) AS total_authors,

                    (SELECT COUNT(*)
                     FROM categories) AS total_categories,

                    (SELECT COUNT(*)
                     FROM members) AS total_members,

                    (SELECT COUNT(*)
                     FROM book_issues
                     WHERE status = 'Issued') AS issued_books,

                    (SELECT COUNT(*)
                     FROM book_issues
                     WHERE status = 'Returned') AS returned_books,

                    (SELECT COUNT(*)
                     FROM book_issues
                     WHERE status = 'Issued'
                     AND due_date < CURDATE()) AS overdue_books,

                    (SELECT COALESCE(SUM(quantity), 0)
                     FROM books) AS available_stock
            """

            cursor.execute(query)

            return cursor.fetchone()

        except Exception as e:

            raise RuntimeError(
                f"Unable to load dashboard statistics: {e}"
            )

        finally:

            if cursor:
                cursor.close()

            connection.close()

