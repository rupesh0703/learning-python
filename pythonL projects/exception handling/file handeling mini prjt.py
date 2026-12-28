stu_id=0
def show():
    print("===== ADMIN =====")
    print("1. Add Student (A)")
    print("2. View Student (V)")
    print("3. Exit (X)")
    print("4. Search (S)")
    
def ageverify():
    while True:
        
        try:
            age=int(input("Enter Your Age : "))
            if age<=0:
                        print("Enter a valid number")
            else:
                return age
                 
        except ValueError:
           print("Only Numbers")
           continue
           
def nameverify():
    while True:
        stu_name=input("Enter Your Name : ").strip()
        if stu_name=="":
            print("Enter the Valid Name")
        else:
            return stu_name
#Need to how 
def gene_id():
    global stu_id
    stu_id+=1
    return f"STUoka{stu_id:03d}"

while True:
    show()
    user=input("Enter Your Choice : ").lower()
    if user=="a":
        stu_name=nameverify()
        age=ageverify()
        course=(input("Enter the Course : "))
        with open("Student_records.txt","a") as file :
            file.write(f"Name: {stu_name}\nAge: {age}\nCourse: {course}\n\n")
            print("Student added successfully")
    elif user=="s":
        try:
            with open("Student_records.txt","r") as file :
                cont=file.read()
                records=cont.split("\n\n")
                search=input("Enter The Student Name").strip().lower()
                found=False
                if search=="":
                    print("Enter the Valid Name")
                else:
                    for record in records:
                        if search in record.lower():
                            print(record)
                            found=True
                    if not found:
                        print("student not found")
        except FileNotFoundError:
            print("Student Record Not Found")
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