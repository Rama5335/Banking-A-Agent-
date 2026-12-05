import psycopg2
from config import DB_HOST, DB_NAME, DB_USER, DB_PASSWORD, DB_PORT

def connect_db():
    try:
        connection = psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            port=DB_PORT
        )

        print("✅ Connected to PostgreSQL successfully!")
        return connection

    except Exception as e:
        print("❌ Connection failed!")
        print(e)

if __name__ == "__main__":
    connect_db()