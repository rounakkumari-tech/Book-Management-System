
import mysql.connector
from mysql.connector import Error


class DBConnection:

    @staticmethod
    def get_connection():

        try:
            connection = mysql.connector.connect(
                host="localhost",
                user="root",
                password="rounak",
                database="book_management"
            )

            if connection.is_connected():
                print("Database connected successfully!")
                return connection

        except Error as e:
            print("Database connection error:", e)

        return None
