try:
    ac=int(input("account balance : "))
    withdraw=int(input("How much  to withdraw : "))
    if  withdraw<=0:
        raise ValueError("not less than 0")
    if withdraw>ac:
        print("Insuffient Balance")
    else:
        remaing=ac-withdraw
        print(f"Remaining Balance {remaing}")
except ValueError as e :
    print('error',e)
finally:
    print("Thank You Visit Again")
