import mysql.connector
connection = mysql.connector.connect(
    host = "127.0.0.1", 
    port = 3306, 
    user = "root",
    password = "root",
    database = "school_db",

    )
cursor = connection.cursor()
cursor.execute("SHOW TABLES")
for i in cursor.fetchall():
    print(i)
cursor.execute("DROP TABLES IF EXISTS Emp, Teachers, Emp3, Employ3, Employees")
cursor.execute("create table Teachers(name varchar(200), salary int(6))")
print("Finished creating the table.")
SQLform2 = "INSERT INTO Teachers (name, salary) VALUES(%s, %s)"
employ_data2 = [("Preeti", 94350), ("Araav", 84500), ("Yvette", 67390), ("Celine", 98532)]
cursor.executemany(SQLform2, employ_data2)
cursor.execute("SELECT * FROM Teachers")
data = cursor.fetchall()
print(data)
cursor.execute("UPDATE Teachers set salary = 80000 where name = 'Preeti'")
cursor.execute("DELETE FROM TEACHERS WHERE salary < 70000")
#data = cursor.fetchmany()
# cursor.close()
# connection.close()
connection.commit()