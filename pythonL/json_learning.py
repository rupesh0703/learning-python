import json
students = []
def display():
    print("1.Add Student  (A)")
    print("2.View Student (V)")
    print("3.Update       (U)")
    print("4.Exit         (X)")

while True:
    display()
    choice1=input("Enter : ").lower().strip()
    if choice1=="a":
        name=input("Enter the stu name : ").strip()
        age=int(input("Enter the Age : "  ))
        course=input("Enter the Course : ")
        student={"name":name,
                 "age": age,
                 "course":course}
        students.append(student)
        try:
            with open("pract.json", "r") as file:
                old_students = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            old_students = []

        old_students.extend(students)
        with open("pract.json","w") as file:
            json.dump(old_students,file,indent=4)
    elif choice1=="u":
        try :
            with open("pract.json","r") as file:
                upstudent=json.load(file)
                ask=input("Enter The Student Name To Update : ")
                if not upstudent:
                    print("Student Not Found")
                else:
                    for student in upstudent:
                        if ask==student[name]:
                            choiceup=input("What To Update Name(N),Age(A),Course(C) : ")       

        except FileNotFoundError:
            print("Student File Not Found")
        except json.JSONDecodeError:
            print("Json File Not Found")
    
    elif choice1=="v":
        try:
            with open("pract.json", "r") as file:
                nstudents=json.load(file)
            if not nstudents:
                print("No Students Record Found")
            else:
                for student in nstudents:
                    print("--------------------")
                    print("Name:", student["name"])
                    print("Age:", student["age"])
                    print("Course:", student["course"])
        except FileNotFoundError:
            print("Student File Not Found")
        except json.JSONDecodeError:
            print("Json File Is Empty")
    elif choice1=="x":
        print("session complete")
        break

