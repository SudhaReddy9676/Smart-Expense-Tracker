import mysql.connector

# This connects your Python code to MySQL
def get_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root123",
        database="expense_tracker"
    )
    return connection