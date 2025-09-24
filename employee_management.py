# Employee Management System in Python
import os
import re
import mysql.connector
from mysql.connector import Error

# -------------------- Database Connection --------------------
try:
    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="shabeeb390"
    )
    cursor = con.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS employee")
    con.commit()
    con.database = 'employee'  # Connect to the database
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS empdata (
            Id INT PRIMARY KEY,
            Name VARCHAR(255),
            Email_Id VARCHAR(255),
            Phone_no BIGINT,
            Address TEXT,
            Post VARCHAR(100),
            Salary BIGINT
        )
    """)
    con.commit()
    print("✅ Database and table ready!")
except Error as e:
    print(f"❌ Error connecting to MySQL: {e}")
    exit(1)

# -------------------- Regex Patterns --------------------
email_regex = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
phone_pattern = re.compile("(0|91)?[7-9][0-9]{9}")

# -------------------- Helper Functions --------------------
def check_employee(emp_id):
    c = con.cursor(buffered=True)
    c.execute("SELECT * FROM empdata WHERE Id=%s", (emp_id,))
    return c.rowcount > 0

def check_employee_name(emp_name):
    c = con.cursor(buffered=True)
    c.execute("SELECT * FROM empdata WHERE Name=%s", (emp_name,))
    return c.rowcount > 0

# -------------------- Employee Functions --------------------
def Add_Employ():
    print("{:>60}".format("-->> Add Employee <<--"))
    while True:
        Id = input("Enter Employee Id: ")
        if check_employee(Id):
            print("Employee ID Already Exists!")
        else:
            break

    while True:
        Name = input("Enter Employee Name: ")
        if check_employee_name(Name):
            print("Employee Name Already Exists!")
        else:
            break

    while True:
        Email_Id = input("Enter Employee Email: ")
        if re.fullmatch(email_regex, Email_Id):
            break
        print("Invalid Email!")

    while True:
        Phone_no = input("Enter Employee Phone No.: ")
        if phone_pattern.match(Phone_no):
            break
        print("Invalid Phone Number!")

    Address = input("Enter Employee Address: ")
    Post = input("Enter Employee Post: ")
    Salary = input("Enter Employee Salary: ")

    sql = 'INSERT INTO empdata VALUES (%s,%s,%s,%s,%s,%s,%s)'
    cursor = con.cursor()
    cursor.execute(sql, (Id, Name, Email_Id, Phone_no, Address, Post, Salary))
    con.commit()
    print("✅ Employee Added Successfully!")
    input("Press Enter to continue...")

def Display_Employ():
    print("{:>60}".format("-->> Display Employees <<--"))
    cursor = con.cursor()
    cursor.execute("SELECT * FROM empdata")
    records = cursor.fetchall()
    if not records:
        print("No records found.")
    for r in records:
        print(f"ID: {r[0]}, Name: {r[1]}, Email: {r[2]}, Phone: {r[3]}, Address: {r[4]}, Post: {r[5]}, Salary: {r[6]}")
    input("Press Enter to continue...")

def Update_Employ():
    print("{:>60}".format("-->> Update Employee <<--"))
    Id = input("Enter Employee Id: ")
    if not check_employee(Id):
        print("Employee not found!")
        input("Press Enter to continue...")
        return

    while True:
        Email_Id = input("Enter new Email: ")
        if re.fullmatch(email_regex, Email_Id):
            break
        print("Invalid Email!")
    while True:
        Phone_no = input("Enter new Phone No.: ")
        if phone_pattern.match(Phone_no):
            break
        print("Invalid Phone Number!")
    Address = input("Enter new Address: ")

    sql = "UPDATE empdata SET Email_Id=%s, Phone_no=%s, Address=%s WHERE Id=%s"
    cursor = con.cursor()
    cursor.execute(sql, (Email_Id, Phone_no, Address, Id))
    con.commit()
    print("✅ Employee Updated!")
    input("Press Enter to continue...")

def Promote_Employ():
    print("{:>60}".format("-->> Promote Employee <<--"))
    Id = input("Enter Employee Id: ")
    if not check_employee(Id):
        print("Employee not found!")
        input("Press Enter to continue...")
        return
    Amount = int(input("Enter salary increase: "))
    cursor = con.cursor()
    cursor.execute("SELECT Salary FROM empdata WHERE Id=%s", (Id,))
    salary = cursor.fetchone()[0]
    new_salary = salary + Amount
    cursor.execute("UPDATE empdata SET Salary=%s WHERE Id=%s", (new_salary, Id))
    con.commit()
    print("✅ Employee Promoted!")
    input("Press Enter to continue...")

def Remove_Employ():
    print("{:>60}".format("-->> Remove Employee <<--"))
    Id = input("Enter Employee Id: ")
    if not check_employee(Id):
        print("Employee not found!")
        input("Press Enter to continue...")
        return
    cursor = con.cursor()
    cursor.execute("DELETE FROM empdata WHERE Id=%s", (Id,))
    con.commit()
    print("✅ Employee Removed!")
    input("Press Enter to continue...")

def Search_Employ():
    print("{:>60}".format("-->> Search Employee <<--"))
    Id = input("Enter Employee Id: ")
    if not check_employee(Id):
        print("Employee not found!")
        input("Press Enter to continue...")
        return
    cursor = con.cursor()
    cursor.execute("SELECT * FROM empdata WHERE Id=%s", (Id,))
    r = cursor.fetchone()
    print(f"ID: {r[0]}, Name: {r[1]}, Email: {r[2]}, Phone: {r[3]}, Address: {r[4]}, Post: {r[5]}, Salary: {r[6]}")
    input("Press Enter to continue...")

# -------------------- Menu --------------------
def menu():
    while True:
        os.system('cls' if os.name=='nt' else 'clear')
        print("{:>60}".format("******** Employee Management System ********"))
        print("1. Add Employee")
        print("2. Display Employees")
        print("3. Update Employee")
        print("4. Promote Employee")
        print("5. Remove Employee")
        print("6. Search Employee")
        print("7. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            Add_Employ()
        elif choice == '2':
            Display_Employ()
        elif choice == '3':
            Update_Employ()
        elif choice == '4':
            Promote_Employ()
        elif choice == '5':
            Remove_Employ()
        elif choice == '6':
            Search_Employ()
        elif choice == '7':
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")
            input("Press Enter to continue...")

# -------------------- Run Program --------------------
menu()
