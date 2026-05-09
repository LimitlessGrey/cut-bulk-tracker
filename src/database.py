"""Database access layer for the weight tracker."""
import os
import mysql.connector
from contextlib import contextmanager
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "database": os.getenv("DB_NAME"),
}

LOG_FIELDS = [
    "weight",
    "ingested_calories",
    "protein_g",
    "carbs_g",
    "fat_g",
    "training_done",
    "steps",
]


@contextmanager
def get_connection():
    conn = mysql.connector.connect(**DB_CONFIG)
    try:
        yield conn
    finally:
        conn.close()


def get_log_by_date(target_date):
    with get_connection() as conn:
        with conn.cursor(dictionary=True) as cursor:
            cursor.execute(
                "SELECT * FROM weight_log WHERE date = %s",
                (target_date,)
            )
            return cursor.fetchone()


def insert_log(log_date, data):
    fields = ["date"] + [f for f in LOG_FIELDS if f in data]
    values = [log_date] + [data[f] for f in LOG_FIELDS if f in data]
    placeholders = ", ".join(["%s"] * len(fields))
    columns = ", ".join(fields)
    query = f"INSERT INTO weight_log ({columns}) VALUES ({placeholders})"

    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(query, values)
        conn.commit()


def update_log(log_date, data):
    fields_to_update = [f for f in LOG_FIELDS if f in data]
    if not fields_to_update:
        return

    set_clause = ", ".join([f"{f} = %s" for f in fields_to_update])
    values = [data[f] for f in fields_to_update] + [log_date]
    query = f"UPDATE weight_log SET {set_clause} WHERE date = %s"

    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(query, values)
        conn.commit()


def upsert_log(log_date, data):
    if get_log_by_date(log_date):
        update_log(log_date, data)
        return "updated"
    insert_log(log_date, data)
    return "inserted"


def get_all_logs():
    with get_connection() as conn:
        with conn.cursor(dictionary=True) as cursor:
            cursor.execute("SELECT * FROM weight_log ORDER BY date ASC")
            return cursor.fetchall()