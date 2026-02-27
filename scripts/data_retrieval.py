import psycopg2
from psycopg2 import sql

DB_CONFIG = {
    "host": "localhost",
    "database": "swiftops",
    "user": "postgres",
    "password": "postgres",
    "port": 5432
}

TABLE_NAME = "historical_logs"

def get_table_data():
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor()

        query = sql.SQL("SELECT * FROM {}").format(  #SELECT log_key FROM historical_logs LIMIT 11
            sql.Identifier(TABLE_NAME)
        )
        cursor.execute(query)

        rows = cursor.fetchall()
        columns = [desc[0] for desc in cursor.description]

        print(f"\nTable: {TABLE_NAME}")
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