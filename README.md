Python Based Finance System


# Overview #

This project is a Python based backend system designed to manage and analyze financial transactions. It allows users to record income and expenses, view summaries, and perform operations based on role-based access control.
This project simulates a backend system without using frameworks like Flask or Django.


# Features #

1. Financial Records Management
* Add transactions (income/expense)
* View all transactions
* Update transactions
* Delete transactions

2. Summary & Analytics
* Total Income
* Total Expense
* Balance calculation
* Category-wise breakdown

3. Role-Based Access Control
* Viewer - Can view and see summary
* Analyst - Can view, filter, and analyze
* Admin - Full access (CRUD operations)

4. Filtering
* Filter by type (income/expense)
* Filter by category

5. Data Persistence
* Data stored in 'data.json'
* Automatically updated using Python


# Technologies Used #
* Python
* JSON


# How to Run #
1. Make sure Python is installed
2. Save the file as 'demo.py'
3. Run the program

# Example Run #

Select your role (Viewer/Analyst/Admin): Admin

--- MENU ---
1. View Transactions
2. Add Transaction
3. View Summary
4. Filter Transactions
5. Update Transaction
6. Delete Transaction
7. Exit

Enter your choice: 2

Enter amount: 5000
Enter type: income
Enter category: Salary
Enter notes: April salary

Transaction added successfully!


# Project Structure #
project
| --- demo.py
| --- data.json


# Assumptions Made #
* Users are predefined (Admin, Viewer)
* Simple role-based system without authentication
* JSON used instead of database for simplicity


# Error Handling #
* Invalid input handled (e.g., wrong amount)
* Role-based permission checks
* Empty data handling


# Future Improvements #
* Add authentication system
* Use database (SQLite/PostgreSQL)
* Build REST API using Flask/FastAPI
* Add UI (web interface)


# Author #
Developed as part of Python Backend Assignment
