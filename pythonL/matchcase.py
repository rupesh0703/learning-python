num1=float(input("Enter val 1 : "))
num2=float(input("Enter val 2 : "))
operator=str(input("Select the opr add / sub / mul / div =  "))
match operator:
    case "add" :
        print( int(num1+num2))
    case"sub":
        print( int(num1-num2))
    case"mul":
        print( int(num1*num2))
    case"div":
        print(num1/num2)
    case _:
       print(f"{operator} not valid ")