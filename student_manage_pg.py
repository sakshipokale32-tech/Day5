import psycopg

# Database connection
conn = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="python_practice",
    user="postgres",
    password="root"
)

cur=conn.cursor()

choice="yes"
print("1.Insert\n2.List\n3.Find\n4.Update\n5.Delete")

while choice=="yes":
    select=int(input("Enter your choice:"))
    if select==1:
        rollno=int(input("Enter rollno:"))
        name=input("Enter name :")
        score=int(input("Enter score:"))
        #add=[(rollno,name,score)]
        cur.execute(
            """
         INSERT INTO student (rollno,name,score)
        VALUES(%s,%s,%s)
            """,(rollno,name,score)
        )
        conn.commit()
        print("Inserted successfully")

    elif select==2:
        cur.execute("SELECT * FROM student")
        records=cur.fetchall()
        for rows in records:
            print(rows)

    elif select==3:
        find=int(input("Enter rollono:"))
        cur.execute("SELECT * FROM student WHERE rollno=%s",(find,))
        conn.commit()
        records=cur.fetchone()
        if records:
           print("Student Details:")
           print(records)
        else:
           print("Student not found") 
    elif select==4:
        up=input("What you want to update?(name,score,both):")
        if up=="name":
           rollno=int(input("Enter rollno for updating name:"))
           name=input("Enter name :")
           cur.execute("UPDATE student SET name=%s WHERE rollno=%s",(name,rollno) )
           conn.commit()
           print("Name is updated")
        elif up=="score":
             rollno=int(input("Enter rollno for updating score:"))
             score=int(input("Enter score :"))
             cur.execute("UPDATE student SET score=%s WHERE rollno=%s",(score,rollno) )
             conn.commit()
             print("Score is updated")  
        elif up=="both":
            rollno=int(input("Enter rollno for updating name and score:"))
            name=input("Enter name :")
            score=int(input("Enter score :"))
            cur.execute("UPDATE student SET name=%s,score=%s WHERE rollno=%s",(name,score,rollno))
            conn.commit()
            print("Name and Score is updated") 
    elif select==5:
        rollno=int(input("Enter rollono to delete that record:"))
        cur.execute("DELETE FROM student WHERE rollno=%s",(rollno,)) 
        print(f"Record of {rollno} is deleted")
        conn.commit()            
    choice=input("Do you want to continue?(yes/no)")

cur.close()
conn.close()
