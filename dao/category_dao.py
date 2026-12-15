
from config.db_connection import DBConnection
from model.category import Category


class CategoryDAO:

    # =================================
    # ADD CATEGORY
    # =================================

    @staticmethod
    def add_category(category):

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:

            cursor = connection.cursor()

            query = """
                INSERT INTO categories (category_name)
                VALUES (%s)
            """

            cursor.execute(
                query,
                (category.category_name,)
            )

            connection.commit()

            category_id = cursor.lastrowid

            print("Category added successfully!")

            return category_id

        except Exception as e:

            connection.rollback()
            raise RuntimeError(f"Unable to add category: {e}")

        finally:

            if cursor:
                cursor.close()

            connection.close()

    # =================================
    # GET ALL CATEGORIES
    # =================================

    @staticmethod
    def get_all_categories():

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:

            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT category_id, category_name
                FROM categories
                ORDER BY category_id DESC
            """

            cursor.execute(query)

            records = cursor.fetchall()

            categories = []

            for record in records:

                category = Category(
                    category_id=record["category_id"],
                    category_name=record["category_name"]
                )

                categories.append(category)

            return categories

        finally:

            if cursor:
                cursor.close()

            connection.close()

    # =================================
    # GET CATEGORY BY ID
    # =================================

    @staticmethod
    def get_category_by_id(category_id):

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:

            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT category_id, category_name
                FROM categories
                WHERE category_id = %s
            """

            cursor.execute(query, (category_id,))

            record = cursor.fetchone()

            if record:

                return Category(
                    category_id=record["category_id"],
                    category_name=record["category_name"]
                )

            return None

        finally:

            if cursor:
                cursor.close()

            connection.close()

    # =================================
    # UPDATE CATEGORY
    # =================================

    @staticmethod
    def update_category(category):

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:

            cursor = connection.cursor()

            query = """
                UPDATE categories
                SET category_name = %s
                WHERE category_id = %s
            """

            cursor.execute(
                query,
                (
                    category.category_name,
                    category.category_id
                )
            )

            connection.commit()

            return cursor.rowcount > 0

        except Exception as e:

            connection.rollback()
            raise RuntimeError(f"Unable to update category: {e}")

        finally:

            if cursor:
                cursor.close()

            connection.close()

    # =================================
    # DELETE CATEGORY
    # =================================

    @staticmethod
    def delete_category(category_id):

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:

            cursor = connection.cursor()

            query = """
                DELETE FROM categories
                WHERE category_id = %s
            """

            cursor.execute(query, (category_id,))

            connection.commit()

            return cursor.rowcount > 0

        except Exception as e:

            connection.rollback()
            raise RuntimeError(f"Unable to delete category: {e}")

        finally:

            if cursor:
                cursor.close()

            connection.close()

    # =================================
    # SEARCH CATEGORY
    # =================================

    @staticmethod
    def search_categories(keyword):

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:

            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT category_id, category_name
                FROM categories
                WHERE category_name LIKE %s
                ORDER BY category_id DESC
            """

            cursor.execute(
                query,
                (f"%{keyword}%",)
            )

            records = cursor.fetchall()

            categories = []

            for record in records:

                category = Category(
                    category_id=record["category_id"],
                    category_name=record["category_name"]
                )

                categories.append(category)

            return categories

        finally:

            if cursor:
                cursor.close()

            connection.close()
