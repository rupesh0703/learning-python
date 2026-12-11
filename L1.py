num1=float(input("Enter val 1 : "))
num2=float(input("Enter val 2 : "))
operator=str(input("Select the opr add / sub / mul / div =  "))

if operator=="add":
   print( int(num1+num2))
elif operator=="sub":
   print( int(num1-num2))
elif operator=="mul":
   print( int(num1*num2))
elif num2==0:
   print( "Cannot divisible by 0")
elif operator=="div":
   print(num1/num2)
else:
   print(f"{operator} not valid ")