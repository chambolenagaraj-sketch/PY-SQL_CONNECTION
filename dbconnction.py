import mysql.connector

# Connection
mydb = mysql.connector.connect(
    host="localhost",
    port=3307,
    user="root",
    password="Nagu@8088"
)

mycursor = mydb.cursor()

# Create Database
mycursor.execute("CREATE DATABASE IF NOT EXISTS studentdb")
mycursor.execute("USE studentdb")

# Create Table
mycursor.execute("""
CREATE TABLE IF NOT EXISTS student(
    id INT PRIMARY KEY,
    name VARCHAR(50),
    age INT,
    city VARCHAR(50)
)
""")

mydb.commit()

while True:

    print("\n===== MENU =====")
    print("1. Insert Record")
    print("2. Display Records")
    print("3. Update Record")
    print("4. Delete Record")
    print("5. Add Column")
    print("6. Modify Column")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    match choice:

        # INSERT
        case 1:
            id = int(input("Enter ID: "))
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            city = input("Enter City: ")

            sql = "INSERT INTO student VALUES(%s,%s,%s,%s)"
            val = (id, name, age, city)

            mycursor.execute(sql, val)
            mydb.commit()

            print("Record Inserted Successfully.")

        # DISPLAY
        case 2:
            mycursor.execute("SELECT * FROM student")
            result = mycursor.fetchall()

            print("\nStudent Records")
            for row in result:
                print(row)

        # UPDATE
        case 3:
            id = int(input("Enter Student ID: "))
            city = input("Enter New City: ")

            sql = "UPDATE student SET city=%s WHERE id=%s"
            mycursor.execute(sql, (city, id))
            mydb.commit()

            print("Record Updated Successfully.")

        # DELETE
        case 4:
            id = int(input("Enter Student ID to Delete: "))

            sql = "DELETE FROM student WHERE id=%s"
            mycursor.execute(sql, (id,))
            mydb.commit()

            print("Record Deleted Successfully.")

        # ALTER ADD COLUMN
        case 5:
            column = input("Enter New Column Name: ")
            datatype = input("Enter Data Type (INT/VARCHAR(30)/FLOAT): ")

            sql = f"ALTER TABLE student ADD {column} {datatype}"
            mycursor.execute(sql)
            mydb.commit()

            print("Column Added Successfully.")

        # ALTER MODIFY COLUMN
        case 6:
            column = input("Enter Column Name: ")
            datatype = input("Enter New Data Type: ")

            sql = f"ALTER TABLE student MODIFY {column} {datatype}"
            mycursor.execute(sql)
            mydb.commit()

            print("Column Modified Successfully.")
# dinner done
        # EXIT
        case 7:
            print("Thank You!")
            break

        case _:
            print("Invalid Choice.")

mycursor.close()
mydb.close()