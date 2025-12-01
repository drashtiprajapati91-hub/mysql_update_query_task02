import mysql.connector

try:
    # 1. Connect to XAMPP MySQL
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="testdb",
        port=3306
    )

    cursor = conn.cursor()
    print("Connected to XAMPP MySQL!")

    # Ask user for input
    emp_id = int(input("Enter employee ID to update: "))
    new_salary = int(input("Enter new salary: "))

    # UPDATE query
    query = "UPDATE employees SET salary = %s WHERE emp_id = %s"
    values = (new_salary, emp_id)

    # Execute and commit
    cursor.execute(query, values)
    conn.commit()

    # 5. Check if updated
    if cursor.rowcount > 0:
        print(" Salary updated successfully!")
        cursor.execute("SELECT * FROM employees WHERE emp_id = %s", (emp_id,))
        updated_record = cursor.fetchone()
        print(" Updated Record:", updated_record)
    else:
        print(" No employee found with this ID.")

except mysql.connector.Error as e:
    print(" Error:", e)

finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
