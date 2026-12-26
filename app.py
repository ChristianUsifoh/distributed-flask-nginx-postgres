import os
import socket
import psycopg
from flask import Flask

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "postgres")
DB_NAME = os.getenv("DB_NAME", "appdb")
DB_USER = os.getenv("DB_USER", "appuser")
DB_PASSWORD = os.getenv("DB_PASSWORD", "apppassword")

@app.route("/")
def home():
    instance = socket.gethostname()
    with psycopg.connect(
        host=DB_HOST,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    ) as conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS requests (
                    id SERIAL PRIMARY KEY,
                    instance VARCHAR(100),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            cur.execute(
                "INSERT INTO requests (instance) VALUES (%s) RETURNING id",
                (instance,)
            )
            request_id = cur.fetchone()[0]
    return f"Request #{request_id} handled by {instance}\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
