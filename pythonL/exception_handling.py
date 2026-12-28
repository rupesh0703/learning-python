# try:
#     num1=int(input("Enter the value"))
#     num2=int(input("Enter the 2nd value"))
#     print(num1/num2)
# except ZeroDivisionError:
#     print("cannot divide")
# except ValueError:
#     print("Numbers only")
# else:
#     print("Successfull")
# finally :
#     print("Session completed")

age=int(input("Enter your age to continue : "))
if age<18:
    raise ValueError("age must be above 18")
print("eligible")