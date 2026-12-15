
from config.db_connection import DBConnection


class IssueDAO:

    # Issue a book and decrease available stock
    @staticmethod
    def issue_book(issue):

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            # Start transaction
            connection.start_transaction()

            # Check book stock and lock its row
            cursor.execute(
                """
                SELECT quantity
                FROM books
                WHERE book_id = %s
                FOR UPDATE
                """,
                (issue.book_id,)
            )

            book = cursor.fetchone()

            if book is None:
                raise ValueError("Book does not exist")

            if book["quantity"] <= 0:
                raise ValueError("Book is currently out of stock")

            # Check whether member exists
            cursor.execute(
                """
                SELECT member_id
                FROM members
                WHERE member_id = %s
                """,
                (issue.member_id,)
            )

            member = cursor.fetchone()

            if member is None:
                raise ValueError("Member does not exist")

            # Insert issue record
            cursor.execute(
                """
                INSERT INTO book_issues
                (book_id, member_id, issue_date, due_date, status)
                VALUES (%s, %s, %s, %s, 'Issued')
                """,
                (
                    issue.book_id,
                    issue.member_id,
                    issue.issue_date,
                    issue.due_date
                )
            )

            issue_id = cursor.lastrowid

            # Decrease book quantity
            cursor.execute(
                """
                UPDATE books
                SET quantity = quantity - 1
                WHERE book_id = %s
                """,
                (issue.book_id,)
            )

            # Save both changes together
            connection.commit()

            return issue_id

        except Exception as e:
            connection.rollback()

            if isinstance(e, ValueError):
                raise

            raise RuntimeError(f"Unable to issue book: {e}")

        finally:
            if cursor:
                cursor.close()

            connection.close()

    # Display all issue records
    @staticmethod
    def get_all_issues():

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT
                    bi.issue_id,
                    bi.book_id,
                    b.title AS book_title,
                    bi.member_id,
                    m.member_name,
                    bi.issue_date,
                    bi.due_date,
                    bi.return_date,
                    bi.status
                FROM book_issues bi
                JOIN books b ON bi.book_id = b.book_id
                JOIN members m ON bi.member_id = m.member_id
                ORDER BY bi.issue_id DESC
            """

            cursor.execute(query)

            return cursor.fetchall()

        finally:
            if cursor:
                cursor.close()

            connection.close()

    # Find issue by ID
    @staticmethod
    def get_issue_by_id(issue_id):

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT *
                FROM book_issues
                WHERE issue_id = %s
            """

            cursor.execute(query, (issue_id,))

            return cursor.fetchone()

        finally:
            if cursor:
                cursor.close()

            connection.close()

    # Return a book and increase stock
    @staticmethod
    def return_book(issue_id):

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            connection.start_transaction()

            # Find and lock the issue record
            cursor.execute(
                """
                SELECT book_id, status
                FROM book_issues
                WHERE issue_id = %s
                FOR UPDATE
                """,
                (issue_id,)
            )

            issue = cursor.fetchone()

            if issue is None:
                raise ValueError("Issue record not found")

            if issue["status"] == "Returned":
                raise ValueError("This book has already been returned")

            # Update issue record
            cursor.execute(
                """
                UPDATE book_issues
                SET status = 'Returned',
                    return_date = CURDATE()
                WHERE issue_id = %s
                """,
                (issue_id,)
            )

            # Increase available book quantity
            cursor.execute(
                """
                UPDATE books
                SET quantity = quantity + 1
                WHERE book_id = %s
                """,
                (issue["book_id"],)
            )

            connection.commit()

            return True

        except Exception as e:
            connection.rollback()

            if isinstance(e, ValueError):
                raise

            raise RuntimeError(f"Unable to return book: {e}")

        finally:
            if cursor:
                cursor.close()

            connection.close()

    # Search issue records
    @staticmethod
    def search_issues(keyword):

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT
                    bi.issue_id,
                    bi.book_id,
                    b.title AS book_title,
                    bi.member_id,
                    m.member_name,
                    bi.issue_date,
                    bi.due_date,
                    bi.return_date,
                    bi.status
                FROM book_issues bi
                JOIN books b ON bi.book_id = b.book_id
                JOIN members m ON bi.member_id = m.member_id
                WHERE b.title LIKE %s
                   OR m.member_name LIKE %s
                   OR CAST(bi.issue_id AS CHAR) LIKE %s
                ORDER BY bi.issue_id DESC
            """

            search_value = f"%{keyword}%"

            cursor.execute(
                query,
                (search_value, search_value, search_value)
            )

            return cursor.fetchall()

        finally:
            if cursor:
                cursor.close()

            connection.close()
