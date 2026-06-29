# PostgreSQL Employee Management System

## Overview

This project demonstrates how to connect Python with a PostgreSQL database using the **psycopg2** library. It is a simple menu-driven application that performs basic database operations on an Employee table.

---

## Features

* Connect to a PostgreSQL database
* Create an Employee table
* Insert predefined employee records
* Insert employee records using user input
* Display all employee records
* Display employees with the **HR** job title
* Truncate the Employee table
* Menu-driven interface

---

## Technologies Used

* Python 3
* PostgreSQL
* psycopg2

---

## Project Structure

```text
Employee-Management/
│── main.py
│── README.md
```

---

## Prerequisites

Before running the program, make sure you have:

* Python 3 installed
* PostgreSQL installed and running
* The `psycopg2` library installed

Install psycopg2 using:

```bash
pip install psycopg2
```

---

## Database Configuration

Open `main.py` and update the database credentials in the `get_connection()` function.

```python
def get_connection():
    return psycopg2.connect(
        database="your_database_name",
        user="your_username",
        password="your_password",
        host="localhost",
        port=5432
    )
```

Replace the placeholder values with your PostgreSQL database credentials.

---

## Employee Table Structure

| Column    | Data Type         |
| --------- | ----------------- |
| emp_id    | INT (Primary Key) |
| name      | TEXT              |
| job_title | TEXT              |
| salary    | INT               |

---

## Menu Options

```
========== PostgreSQL Employee Management ==========
1. Establish Connection
2. Create Employee Table
3. Insert Default Data
4. Insert Employee Data
5. Display All Employees
6. Display HR Employees
7. Truncate Employee Table
8. Exit
```

---

## Functions

* `get_connection()` – Creates a PostgreSQL database connection.
* `connection_stablishment()` – Checks the database connection.
* `table()` – Creates the Employee table.
* `data()` – Inserts predefined employee records.
* `data_input_user()` – Inserts employee data entered by the user.
* `extract()` – Displays all employee records.
* `display_hr_employees()` – Displays employees whose job title is **HR**.
* `truncate_table()` – Removes all records from the Employee table.
* `main()` – Runs the menu-driven application.

---

## Learning Outcomes

This project demonstrates:

* Connecting Python to PostgreSQL
* Creating tables
* Inserting records
* Retrieving records
* Using SQL `WHERE` clauses
* Parameterized SQL queries
* Managing database transactions
* Building a menu-driven Python application

---

## Author

**Raj Yadav**

B.Tech Computer Science & Engineering (AI & ML)

Anand Engineering College
