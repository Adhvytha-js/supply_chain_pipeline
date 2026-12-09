"""File 1: Connect to MySQL.
Run this file by itself to test the connection:  python connect_mysql.py
"""
import mysql.connector

DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "root"      # <-- change this
DB_NAME = "supply_chain_db"


def get_connection():
    return mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
    )


if __name__ == "__main__":
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT VERSION()")
    print("Connected! MySQL version:", cursor.fetchone()[0])
    cursor.close()
    conn.close()
