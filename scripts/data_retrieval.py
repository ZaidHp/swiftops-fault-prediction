import psycopg2
from psycopg2 import sql

# Database connection details
DB_CONFIG = {
    "host": "localhost",
    "database": "swiftops",
    "user": "postgres",
    "password": "postgres",
    "port": 5432
}

TABLE_NAME = "user_model_records"

def get_table_data():
    try:
        # Connect to database
        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor()

        # Safe query using psycopg2 SQL module
        query = sql.SQL("SELECT * FROM {}").format(
            sql.Identifier(TABLE_NAME)
        )
        cursor.execute(query)

        rows = cursor.fetchall()
        columns = [desc[0] for desc in cursor.description]

        print(f"\n📌 Table: {TABLE_NAME}")
        print("Columns:", columns)
        print("-" * 50)

        for row in rows:
            print(row)

        cursor.close()
        conn.close()

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    get_table_data()