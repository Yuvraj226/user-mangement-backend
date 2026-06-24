import mysql.connector

from settings import (
    DB_HOST,
    DB_USER,
    DB_PASSWORD,
    DB_NAME
)

conn = mysql.connector.connect(
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASSWORD,
    database=DB_NAME
)

cursor = conn.cursor(
    dictionary=True
)