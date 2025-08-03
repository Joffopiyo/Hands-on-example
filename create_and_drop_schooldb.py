import mysql.connector
import time  # Import the time module

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Israel_February2025"
    )

    # Check if the connection was successful
    if conn.is_connected():
        print("Successfully connected to MySQL server.")

    # Create a cursor object
    cursor = conn.cursor()

    # --- Step 1: Create the new database 'SchoolDB' ---
    database_name = "SchoolDB"
    print(f"\nAttempting to create database '{database_name}'...")
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {database_name}")
    print(f"Database '{database_name}' created successfully!")
    
    # --- PAUSE TO ALLOW YOU TO CHECK YOUR SQL CLIENT ---
    print("\nPausing for 10 seconds. Please check your MySQL client now to see the database.")
    time.sleep(10)

    # --- Step 2: Drop the 'SchoolDB' database ---
    print(f"\nAttempting to drop database '{database_name}'...")
    cursor.execute(f"DROP DATABASE {database_name}")
    print(f"Database '{database_name}' dropped successfully!")

except mysql.connector.Error as err:
    print(f"Error: {err}")

finally:
    # Always close the cursor and connection to free up resources
    if 'cursor' in locals() and cursor is not None:
        cursor.close()
    if 'conn' in locals() and conn is not None:
        conn.close()
    print("\nMySQL connection is closed.")
