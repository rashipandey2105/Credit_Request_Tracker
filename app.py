
import sqlite3
from flask import Flask, render_template, request, redirect, url_for
from database import create_database, save_request, get_all_requests, update_status, get_dashboard_stats, delete_request, search_requests
app = Flask(__name__)

ALLOWED_STATUSES = [
    "Logged",
    "Under Review",
    "Root Cause Identified",
    "Resolution Proposed",
    "Approved",
    "Completed"
]

# Create database
create_database()


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        # Get form data
        client_name = request.form.get("client_name", "").strip()
        amount_input = request.form.get("amount", "").strip()
        reason = request.form.get("reason", "").strip()

        # Validate client name
        if not client_name:
            return render_template(
                "index.html",
                error="Client name cannot be empty."
            )

        # Validate request reason
        if not reason:
            return render_template(
                "index.html",
                error="Please enter the reason for the credit request."
            )

        # Validate amount
        try:
            amount = float(amount_input)

        except ValueError:
            return render_template(
                "index.html",
                error="Please enter a valid numeric amount."
            )

        # Amount must be greater than zero
        if amount <= 0:
            return render_template(
                "index.html",
                error="Amount must be greater than zero."
            )

        # Save valid request with database error handling
        try:
            save_request(client_name, amount, reason)

            return redirect(url_for("dashboard"))

        except sqlite3.Error as e:
            print("Database error:", e)

            return render_template(
                "index.html",
                error="Something went wrong while saving your request. Please try again."
            )

    return render_template("index.html")


@app.route("/dashboard")
def dashboard():

    search_term = request.args.get("search", "").strip()
    status_filter = request.args.get("status", "All")

    try:
        requests = search_requests(search_term, status_filter)
        stats = get_dashboard_stats()

        return render_template(
            "database.html",
            requests=requests,
            stats=stats,
            search_term=search_term,
            status_filter=status_filter
        )

    except sqlite3.Error as e:
        print("Database error:", e)

        return render_template(
            "database.html",
            requests=[],
            stats={
                "total": 0,
                "logged": 0,
                "under_review": 0,
                "completed": 0
            },
            search_term=search_term,
            status_filter=status_filter,
            error="Unable to load credit requests. Please try again."
        )

@app.route("/update_status/<int:request_id>", methods=["POST"])
def change_status(request_id):

    new_status = request.form.get("status")

    # Validate the submitted status
    if new_status not in ALLOWED_STATUSES:
        return "Invalid status selected.", 400

    try:
        update_status(request_id, new_status)

        return redirect(url_for("dashboard"))

    except sqlite3.Error as e:
        print("Database error:", e)
        return "Unable to update request status.", 500

@app.route("/delete_request/<int:request_id>", methods=["POST"])
def remove_request(request_id):

    try:
        delete_request(request_id)

        return redirect(url_for("dashboard"))

    except sqlite3.Error as e:
        print("Database error:", e)
        return "Unable to delete credit request.", 500

def search_requests(search_term="", status_filter=""):

    connection = sqlite3.connect("credit_tracker.db")
    cursor = connection.cursor()

    try:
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

if __name__ == "__main__":
    app.run(debug=True)

    