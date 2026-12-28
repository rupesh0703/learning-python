# file=open("my_details.txt","w")
# file.write("\nMy name is Rupesh")
# file.write("\nmy age is 22")
# file.write("\nmy goal is to become a AI  engineer" )
# file.close()
# file=open("my_details.txt","r")
# cont=file.readlines()
# for line in cont:
#     print(line)
# file.close()
# file=open("my_details.txt","a")
# file.write("\nI Have Done ATM  Simulation Mini Prject")
# file.close()
with open("my_details.txt","a") as file:
    file.write("\nnow im exp the file handling")
with open("my_details.txt","r") as file1:
    cont=file1.read()
    print(cont)