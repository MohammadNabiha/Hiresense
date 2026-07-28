import mysql.connector
from mysql.connector import Error

class Database:

    def __init__(self):

        self.connection = None

        self.connect()

    def connect(self):

        try:

            self.connection = mysql.connector.connect(

                host="localhost",

                user="root",

                password="sreeja",     # Your password

                database="hiresense_db"

            )

        except Error as e:

            print("Database Error :", e)

    def fetch_all(self, query, values=None):

        cursor = self.connection.cursor(dictionary=True)

        if values:

            cursor.execute(query, values)

        else:

            cursor.execute(query)

        return cursor.fetchall()

    def fetch_one(self, query, values=None):

        cursor = self.connection.cursor(dictionary=True)

        if values:

            cursor.execute(query, values)

        else:

            cursor.execute(query)

        return cursor.fetchone()

    def execute(self, query, values=None):

        cursor = self.connection.cursor()

        if values:

            cursor.execute(query, values)

        else:

            cursor.execute(query)

        self.connection.commit()

    def close(self):

        if self.connection:

            self.connection.close()