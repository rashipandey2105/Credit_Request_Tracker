# Credit Request Tracker

A web-based application developed using Python, Flask, and SQLite to manage and track client credit requests.

## Project Overview

The Credit Request Tracker helps users record client credit requests, monitor their progress, and manage requests through different stages using a simple dashboard.

The application provides a centralized platform to submit, view, search, filter, update, and delete credit requests.

## Features

- **Submit Credit Requests:** Enter client name, credit amount, and reason for the request.
- **Input Validation:** Validate client names, request reasons, and credit amounts.
- **Unique Request Numbers:** Automatically generate a unique identification number for each request.
- **Dashboard:** View all submitted credit requests in a structured table.
- **Search and Filter:** Find specific credit requests using search and filtering options.
- **Status Management:** Update requests through six workflow stages:
  - Logged
  - Under Review
  - Root Cause Identified
  - Resolution Proposed
  - Approved
  - Completed
- **Delete Requests:** Remove unwanted credit requests with a confirmation step.
- **Dashboard Statistics:** View total requests and status-wise request counts.
- **SQLite Database:** Store and manage credit request records.

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS

## Project Structure

```text
Credit_Request_Tracker/
│
├── app.py
├── database.py
├── credit_tracker.db
├── requirements.txt
├── .gitignore
├── README.md
│
├── templates/
│   ├── index.html
│   └── database.html
│
├── static/
│   └── style.css
│
└── screenshots/
    ├── 01_home_page.png
    ├── 02_home_page_submit_button.png
    ├── 03_credit_request_table.png
    ├── 04_dashboard_statistics.png
    ├── 05_search_and_filter.png
    ├── 06_status_workflow.png
    └── 07_delete_request.png
```

## Application Screenshots

### 1. Home Page

Displays the credit request form where users can enter client details, credit amount, and the reason for the request.

![Home Page](screenshots/01_home_page.png)

### 2. Home Page – Submit Button

Demonstrates submitting a new credit request through the form.

![Home Page Submit Button](screenshots/02_home_page_submit_button.png)

### 3. Credit Request Table

Displays submitted credit requests, including request number, client name, amount, reason, and status.

![Credit Request Table](screenshots/03_credit_request_table.png)

### 4. Dashboard Statistics

Displays the total number of credit requests and status-wise request counts.

![Dashboard Statistics](screenshots/04_dashboard_statistics.png)

### 5. Search and Filter

Allows users to search and filter credit requests to find specific records.

![Search and Filter](screenshots/05_search_and_filter.png)

### 6. Status Workflow

Demonstrates updating credit request statuses through the available workflow stages.

![Status Workflow](screenshots/06_status_workflow.png)

### 7. Delete Request

Demonstrates deleting a credit request with a confirmation step.

![Delete Request](screenshots/07_delete_request.png)

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

### 2. Open the Project Folder

```bash
cd Credit_Request_Tracker
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

### 5. Open in Browser

Visit:

```text
http://127.0.0.1:5000/
```

## Database

The application uses SQLite to store credit request information.

Each credit request contains:

- Request ID
- Request Number
- Client Name
- Credit Amount
- Reason for Credit
- Request Status
- Creation Date and Time

## How the Application Works

1. The user enters client information in the credit request form.
2. The application validates the submitted information.
3. A unique credit request number is generated.
4. The request is saved in the SQLite database.
5. The dashboard displays the submitted request.
6. Users can search and filter existing requests.
7. Users can update request statuses as they progress through the workflow.
8. Users can delete unwanted requests after confirmation.
9. Dashboard statistics reflect the current request records.

## Learning Outcomes

Through this project, I gained practical experience in:

- Developing web applications using Flask.
- Connecting Python applications with SQLite.
- Handling HTML form submissions.
- Implementing input validation.
- Performing CRUD (Create, Read, Update, Delete) operations.
- Managing database records.
- Implementing search and filtering functionality.
- Creating dashboard statistics.
- Organizing a Python web application.

---

**Project:** Credit Request Tracker

**Technologies:** Python, Flask, SQLite, HTML, CSS