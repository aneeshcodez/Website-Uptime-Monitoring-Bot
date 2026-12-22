
import os

import psycopg
from dotenv import load_dotenv



load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")


# Establish database connection
def get_connection():
    if not DATABASE_URL:
        raise RuntimeError("DATABASE_URL is missing from the .env file")

    return psycopg.connect(DATABASE_URL)


# Check database connection
def setup_db():
    with get_connection() as connect:
        with connect.cursor() as cursor:
            cursor.execute("SELECT 1")

    print("Supabase database connected successfully.")


# Save website status change
def save_status(url, status):
    with get_connection() as connect:
        with connect.cursor() as cursor:
            cursor.execute("""
                INSERT INTO status_changes (url, status)
                VALUES (%s, %s)
            """, (url, status))


# Retrieve existing website state
def get_site(url, email_id):
    with get_connection() as connect:
        with connect.cursor() as cursor:
            cursor.execute("""
                SELECT current_status, failure_count
                FROM sites
                WHERE url = %s AND email_id = %s
            """, (url, email_id))

            result = cursor.fetchone()

    return result


# Register a new website

MAX_SITES_PER_EMAIL = 3


def add_site(url, email_id):
    email_id = email_id.strip().lower()

    with get_connection() as connect:
        with connect.cursor() as cursor:

            # Prevent simultaneous registrations for the same email
            cursor.execute("""
                SELECT pg_advisory_xact_lock(
                    hashtextextended(%s, 0)
                )
            """, (email_id,))

            # Count existing websites for this email
            cursor.execute("""
                SELECT COUNT(*)
                FROM sites
                WHERE LOWER(email_id) = %s
            """, (email_id,))

            site_count = cursor.fetchone()[0]

            # Enforce the maximum limit
            if site_count >= MAX_SITES_PER_EMAIL:
                return "limit_reached"

            # Register the website
            cursor.execute("""
                INSERT INTO sites (url, email_id)
                VALUES (%s, %s)
                ON CONFLICT (url, email_id) DO NOTHING
            """, (url, email_id))

            if cursor.rowcount == 0:
                return "already_exists"

            return "added"



# Update website state
def update_site(url, current_status, failure_count):
    with get_connection() as connect:
        with connect.cursor() as cursor:
            cursor.execute("""
                UPDATE sites
                SET current_status = %s,
                    failure_count = %s
                WHERE url = %s
            """, (current_status, failure_count, url))
