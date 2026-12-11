
import sqlite3

DATABASE_PATH = "employees.db"


def get_connection():

    connection = sqlite3.connect(DATABASE_PATH)

    # Access database columns using their names
    connection.row_factory = sqlite3.Row

    return connection


def create_tables():

    connection = get_connection()

    try:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS employees (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                full_name TEXT NOT NULL,

                email TEXT UNIQUE NOT NULL,

                department TEXT NOT NULL,

                designation TEXT NOT NULL,

                salary REAL NOT NULL CHECK(salary >= 0)

            )
        """)

        connection.commit()

    finally:
        connection.close()


if __name__ == "__main__":

    create_tables()

    print("Employee database created successfully!")
