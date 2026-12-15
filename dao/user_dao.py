from config.db_connection import DBConnection


class UserDAO:

    @staticmethod
    def validate_login(username, password):

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT *
                FROM users
                WHERE username = %s
                AND password = %s
            """

            cursor.execute(query, (username, password))

            user = cursor.fetchone()

            return user is not None

        except Exception as e:
            raise RuntimeError(f"Login database error: {e}")

        finally:
            if cursor:
                cursor.close()

            connection.close()