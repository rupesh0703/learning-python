def show():
    print("===== ADMIN =====")
    print("1. Add Student (A)")
    print("2. View Student (V)")
    print("3. Exit (X)")
    print("4. Search (S)")
    

while True:
    show()
    user=input("Enter Your Choice ").lower()
    if user=="a":
        stu_name=input("Enter Your Name : ")
        age=int(input("Enter Your Age : "))
        Course=(input("Enter the Course : "))
        with open("Student_records.txt","a") as file :
            file.write(f"Name: {stu_name}\nAge: {age}\nCourse: {Course}\n\n")
            print("Student added successfully")
    elif user=="s":
        with open("Student_records.txt","r") as file :
            cont=file.read()
            records=cont.split("\n\n")
            search=input("Enter The Student Name").lower()
            found=False
            for record in records:
                if search in record.lower():
                    print(record)
                    found=True
            if not found:
                print("student not found")
    elif user=="v":
        try:
            with open("Student_records.txt","r")as file :
                cont=file.read()
                print(cont)
        except FileNotFoundError:
            print("Not Found")
    elif user=="x":
        print("session complete")
        break
    else:
        print("Enter the valid input")