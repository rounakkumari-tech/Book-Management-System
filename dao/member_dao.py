
from config.db_connection import DBConnection
from model.member import Member


class MemberDAO:

    @staticmethod
    def add_member(member):

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                INSERT INTO members
                (member_name, email, phone)
                VALUES (%s, %s, %s)
            """

            values = (
                member.member_name,
                member.email,
                member.phone
            )

            cursor.execute(query, values)
            connection.commit()

            return cursor.lastrowid

        except Exception as e:
            connection.rollback()
            raise RuntimeError(f"Unable to add member: {e}")

        finally:
            if cursor:
                cursor.close()
            connection.close()

    @staticmethod
    def get_all_members():

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT *
                FROM members
                ORDER BY member_id DESC
            """

            cursor.execute(query)
            rows = cursor.fetchall()

            members = []

            for row in rows:
                member = Member(
                    member_id=row["member_id"],
                    member_name=row["member_name"],
                    email=row["email"],
                    phone=row["phone"],
                    registration_date=row["registration_date"]
                )

                members.append(member)

            return members

        finally:
            if cursor:
                cursor.close()
            connection.close()

    @staticmethod
    def get_member_by_id(member_id):

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT *
                FROM members
                WHERE member_id = %s
            """

            cursor.execute(query, (member_id,))
            row = cursor.fetchone()

            if row:
                return Member(
                    member_id=row["member_id"],
                    member_name=row["member_name"],
                    email=row["email"],
                    phone=row["phone"],
                    registration_date=row["registration_date"]
                )

            return None

        finally:
            if cursor:
                cursor.close()
            connection.close()

    @staticmethod
    def update_member(member):

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                UPDATE members
                SET member_name = %s,
                    email = %s,
                    phone = %s
                WHERE member_id = %s
            """

            values = (
                member.member_name,
                member.email,
                member.phone,
                member.member_id
            )

            cursor.execute(query, values)
            connection.commit()

            return cursor.rowcount > 0

        except Exception as e:
            connection.rollback()
            raise RuntimeError(f"Unable to update member: {e}")

        finally:
            if cursor:
                cursor.close()
            connection.close()

    @staticmethod
    def delete_member(member_id):

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                DELETE FROM members
                WHERE member_id = %s
            """

            cursor.execute(query, (member_id,))
            connection.commit()

            return cursor.rowcount > 0

        except Exception as e:
            connection.rollback()
            raise RuntimeError(f"Unable to delete member: {e}")

        finally:
            if cursor:
                cursor.close()
            connection.close()

    @staticmethod
    def search_members(keyword):

        connection = DBConnection.get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed")

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT *
                FROM members
                WHERE member_name LIKE %s
                   OR email LIKE %s
                   OR phone LIKE %s
                ORDER BY member_id DESC
            """

            search_value = f"%{keyword}%"

            cursor.execute(
                query,
                (search_value, search_value, search_value)
            )

            rows = cursor.fetchall()

            members = []

            for row in rows:
                member = Member(
                    member_id=row["member_id"],
                    member_name=row["member_name"],
                    email=row["email"],
                    phone=row["phone"],
                    registration_date=row["registration_date"]
                )

                members.append(member)

            return members

        finally:
            if cursor:
                cursor.close()
            connection.close()
