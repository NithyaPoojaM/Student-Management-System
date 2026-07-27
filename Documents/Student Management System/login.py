import sqlite3
connection=sqlite3.connect("student_management.db")
cursor=connection.cursor()
while True:
    a=input("Enter \n1 if you are a staff \n2 if you are a student \n3 To Exit: ")
    if a=="1":
        staff_login=input("Login id: ")
        staff_password=input("Password: ")
        if staff_login=="staff" and staff_password=="sf":
            cursor.execute("""CREATE TABLE if not exists Student(Student_ID integer primary key,Name char(20),Department char(35),Email char(35) not null unique,Phone_number char(10),Attendance_percentage float, cgpa float);""")
            while True:
                print("Select the command you have to perform")
                print("============================================================") 
                print("1.Insert new student")
                print("2.Update the information of the student")
                print("3.Delete the student information")
                print("4.To view the information of the student") 
                print("5.Exit")
                print("============================================================")
                b=input("Enter your choice: ")
                if b=="1":
                    isid=int(input("Student id: "))
                    iname=input("Name: ")
                    idep=input("Department: ")
                    iem=input("Email: ")
                    ipn=input("Phone number: ")
                    iap=float(input("Attendance percentage: "))
                    ic=float(input("cgpa: "))
                    cursor.execute("INSERT INTO Student VALUES(?,?,?,?,?,?,?)" ,(isid,iname,idep,iem,ipn,iap,ic))
                    connection.commit()
                    print("Information of the student is successfully inserted")
                elif b=="2":
                    print("Updates can only be done using Student id")
                    print("Select the heading of the column you have to update")
                    print("================================================") 
                    print("1.Name")
                    print("2.Department")
                    print("3.Email")
                    print("4.Phone number")
                    print("5.Attendance percentage")
                    print("6.cgpa")
                    print("================================================")
                    c=input("Enter your choice: ")
                    if c=="1":
                        uname=input("New Name: ")
                        usid=int(input("Student id: "))
                        cursor.execute("update student set Name=? where Student_ID=?",(uname,usid)) 
                        connection.commit()
                        print("Information of the student is successfully updated")
                    if c=="2":
                        udep=input("New Department: ")
                        usid=int(input("Student id: "))
                        cursor.execute("update student set Department=? where Student_ID=?",(udep,usid)) 
                        connection.commit()
                        print("Information of the student is successfully updated")
                    if c=="3":
                        uem=input("New Email: ")
                        usid=int(input("Student id: "))
                        cursor.execute("update student set Email=? where Student_ID=?",(uem,usid)) 
                        connection.commit()
                        print("Information of the student is successfully updated")
                    if c=="4":
                        upn=input("New Phone number: ")
                        usid=int(input("Student id: "))
                        cursor.execute("update student set Phone_number=? where Student_ID=?",(upn,usid)) 
                        connection.commit()
                        print("Information of the student is successfully updated") 
                    if c=="5":
                        uap=float(input("New Attendance percentage: "))
                        usid=int(input("Student id: "))
                        cursor.execute("update student set Attendance_percentage=? where Student_ID=?",(uap,usid)) 
                        connection.commit()
                        print("Information of the student is successfully updated")   
                    if c=="6":
                        uc=float(input("New CGPA: "))
                        usid=int(input("Student id: "))
                        cursor.execute("update student set cgpa=? where Student_ID=?",(uc,usid)) 
                        connection.commit()
                        print("Information of the student is successfully updated")   
                elif b=="3":
                    dsid=int(input("Enter the id of the student that you want to delete"))
                    cursor.execute("delete from Student where Student_ID=?",(dsid,))
                    connection.commit()
                    print("Information of the student is successfully deleted")
                elif b=="4":
                    d=input("Enter \n1.To view the complete table \n2.To view the information of particular student: ")
                    if d=="1":
                        cursor.execute("select * from Student")
                        result=cursor.fetchall()
                        for r in result:
                            print(r)
                    elif d=="2":
                        ssid=input("Student id: ")
                        cursor.execute("select * from Student where Student_ID=?",(ssid,))
                        results=cursor.fetchall()
                        for r in results:
                            print(r)
                    else:
                        print("Invalid choice")
                elif b=="5":
                    break
                else:
                    print("Invalid choice")
                    print("Enter a number from 1 to 5")      
        else:
            print("Invalid login id or password")
    elif a=="2":
        student_login=input("Login id: ")
        student_password=input("Password: ")
        if student_login=="student" and student_password=="st":
            ssid=input("Student id: ")
            cursor.execute("select * from Student where Student_ID=?",(ssid,))
            results=cursor.fetchall()
            for r in results:
                print(r)
        else:
            print("Invalid login id or password")
    elif a=="3":
        break
    else:
        print("Invalid choice")
e=input("If you have to drop the table and generate new table enter 'Y'")
if e=="y":
    cursor.execute("drop table student;")
print("Thank you")
print("Have a nice day") 