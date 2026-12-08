
import sqlite3
import uuid


# 1. Create database and table
def create_database():

    connection = sqlite3.connect("credit_tracker.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS credit_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            request_number TEXT UNIQUE NOT NULL,
            client_name TEXT NOT NULL,
            amount NUMERIC NOT NULL,
            reason_for_request TEXT NOT NULL,
            status TEXT DEFAULT 'Logged',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


# 2. Save a new credit request
def save_request(client_name, amount, reason):

    connection = None

    try:
        connection = sqlite3.connect("credit_tracker.db")
        cursor = connection.cursor()

        request_number = "CR-" + uuid.uuid4().hex[:8].upper()

        cursor.execute("""
            INSERT INTO credit_requests
            (request_number, client_name, amount, reason_for_request)
            VALUES (?, ?, ?, ?)
        """, (request_number, client_name, amount, reason))

        connection.commit()

    except sqlite3.Error:
        if connection:
            connection.rollback()
        raise

    finally:
        if connection:
            connection.close()


# 3. Update credit request status
def update_status(request_id, new_status):

    connection = sqlite3.connect("credit_tracker.db")

    try:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE credit_requests
            SET status = ?
            WHERE id = ?
        """, (new_status, request_id))

        connection.commit()

    finally:
        connection.close()


# 4. Get all credit requests
def get_all_requests():

    connection = sqlite3.connect("credit_tracker.db")

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT * FROM credit_requests
            ORDER BY id DESC
        """)

        requests = cursor.fetchall()

        return requests

    finally:
        connection.close()


# 5. Calculate dashboard statistics
def get_dashboard_stats():

    connection = sqlite3.connect("credit_tracker.db")

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                COUNT(*),
                SUM(CASE WHEN status = 'Logged' THEN 1 ELSE 0 END),
                SUM(CASE WHEN status = 'Under Review' THEN 1 ELSE 0 END),
                SUM(CASE WHEN status = 'Completed' THEN 1 ELSE 0 END)
            FROM credit_requests
        """)

        result = cursor.fetchone()

        stats = {
            "total": result[0] or 0,
            "logged": result[1] or 0,
            "under_review": result[2] or 0,
            "completed": result[3] or 0
        }

        return stats

    finally:
        connection.close()


# 6. Delete a credit request
def delete_request(request_id):

    connection = sqlite3.connect("credit_tracker.db")

    try:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM credit_requests
            WHERE id = ?
        """, (request_id,))

        connection.commit()

    finally:
        connection.close()


# 7. Search and filter credit requests
def search_requests(search_term="", status_filter=""):

    connection = sqlite3.connect("credit_tracker.db")

    try:
        cursor = connection.cursor()

        query = """
            SELECT * FROM credit_requests
            WHERE (client_name LIKE ? OR request_number LIKE ?)
        """

        search_value = "%" + search_term + "%"

        parameters = [search_value, search_value]

        if status_filter and status_filter != "All":
            query += " AND status = ?"
            parameters.append(status_filter)

        query += " ORDER BY id DESC"

        cursor.execute(query, parameters)

        requests = cursor.fetchall()

        return requests

    finally:
        connection.close()
