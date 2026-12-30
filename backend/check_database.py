from database import get_db_connection
import mysql.connector

connection = None
cursor = None

try:
    connection = get_db_connection()

    if connection.is_connected():
        print("Database connection successful!")

        cursor = connection.cursor()

        cursor.execute("SELECT DATABASE()")
        print("Connected database:", cursor.fetchone()[0])

        cursor.execute("SELECT CURRENT_USER()")
        print("Connected user:", cursor.fetchone()[0])

        cursor.execute("SHOW TABLES")

        print("\nAvailable tables:")

        for table in cursor.fetchall():
            print(table[0])

except mysql.connector.Error as error:
    print("Database connection failed:", error)

finally:
    if cursor is not None:
        cursor.close()

    if connection is not None:
        connection.close()
        print("\nDatabase connection closed.")