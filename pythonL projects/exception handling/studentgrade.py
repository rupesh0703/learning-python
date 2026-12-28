try:
    student=str(input("Enter Your Name  : "))
    sub1=int(input("Enter the sub1 mark : "))
    sub2=int(input("Enter the sub2 mark : "))
    sub3=int(input("Enter the sub3 mark : "))
    if sub1<0 or sub1>100:
        raise ValueError("Marks Can't be less than 0 or more than 100")
    elif sub2<0 or sub2>100:
        raise ValueError("Marks Can't be less than 0 or more than 100")
    elif sub3<0 or sub3>100:
        raise ValueError("Marks Can't be less than 0 or more than 100")
    else:
        total=sub3+sub1+sub2
        avr=total/3
    if avr >= 90:
        grade="A"
    elif avr >= 75:
        grade="B"
    elif avr>=50 :
        grade="C"
    else:
        grade="F"
except ValueError as e:
    print("Eror",e)
else :
    print(f"Name : {student}")
    print(f"Toatal : {total}")
    print(f"Average : {int(avr)}%")
    print(f"Grade : {grade}")

finally:
    print("Session Complete")
   
    
