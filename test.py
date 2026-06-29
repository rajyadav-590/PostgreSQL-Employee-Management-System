#importing psycopg2
import psycopg2


# Function to establish connection
# Update the following database credentials before running the program.
def get_connection():
    return psycopg2.connect(
        database="your_database_name",
        user="your_username",
        password="your_password",
        host="localhost",
        port=5432
    )

# Check database connection
def connection_stablishment():
    connect = get_connection()
    print("Connection established successfully.")
    connect.close()


# Creating Employee table
def table():
    connect = get_connection()
    cursor = connect.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Employee(
            emp_id INT PRIMARY KEY,
            name TEXT,
            job_title TEXT,
            salary INT
        );
    """)

    connect.commit()
    print("Table created successfully.")

    cursor.close()
    connect.close()


# Insert predefined data
def data():
    connect = get_connection()
    cursor = connect.cursor()

    cursor.execute("""
        INSERT INTO Employee(emp_id, name, job_title, salary)
        VALUES
        (1, 'ram', 'sales', 50000),
        (2, 'shyam', 'it', 80000),
        (3, 'suresh', 'hr', 40000)
        ON CONFLICT (emp_id) DO NOTHING;
    """)

    connect.commit()
    print("Data inserted successfully.")

    cursor.close()
    connect.close()


# Insert data from user
def data_input_user():
    connect = get_connection()
    cursor = connect.cursor()

    emp_id = int(input("Enter Employee ID: "))
    name = input("Enter Employee Name: ")
    job_title = input("Enter Job Title: ")
    salary = int(input("Enter Salary: "))

    query = """
        INSERT INTO Employee(emp_id, name, job_title, salary)
        VALUES (%s, %s, %s, %s);
    """

    cursor.execute(query, (emp_id, name, job_title, salary))

    connect.commit()
    print("Employee inserted successfully.")

    cursor.close()
    connect.close()


# Display all employees
def extract():
    connect = get_connection()
    cursor = connect.cursor()

    cursor.execute("SELECT * FROM Employee;")
    rows = cursor.fetchall()

    print("\nEmployee Records:")
    for row in rows:
        print(row)

    cursor.close()
    connect.close()


# Display employees with HR job title
def display_hr_employees():
    connect = get_connection()
    cursor = connect.cursor()

    cursor.execute("SELECT * FROM Employee WHERE job_title = 'hr';")
    rows = cursor.fetchall()

    print("\nHR Employees:")
    for row in rows:
        print(row)

    cursor.close()
    connect.close()


# Truncate Employee table
def truncate_table():
    connect = get_connection()
    cursor = connect.cursor()

    cursor.execute("TRUNCATE TABLE Employee;")

    connect.commit()
    print("Table truncated successfully.")

    cursor.close()
    connect.close()


# Main Menu
def main():
    while True:
        print("\n========== PostgreSQL Employee Management ==========")
        print("1. Establish Connection")
        print("2. Create Employee Table")
        print("3. Insert Default Data")
        print("4. Insert Employee Data")
        print("5. Display All Employees")
        print("6. Display HR Employees")
        print("7. Truncate Employee Table")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            connection_stablishment()

        elif choice == "2":
            table()

        elif choice == "3":
            data()

        elif choice == "4":
            data_input_user()

        elif choice == "5":
            extract()

        elif choice == "6":
            display_hr_employees()

        elif choice == "7":
            truncate_table()

        elif choice == "8":
            print("Thank you! Program exited successfully.")
            break

        else:
            print("Invalid choice! Please enter a number between 1 and 8.")


# Program starts here
if __name__ == "__main__":
    main()