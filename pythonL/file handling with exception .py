# try:
#     with open("student.txt","r")as file:
#         cont=file.read()
#         print(cont)
# except FileNotFoundError:
#     print("Student File Not Found")

try:
    with open("my_details.txt","x")as file:
        file.write("HI")
        
except FileExistsError:
    print(" File  Already exist")