p=0
r=0
t=0
while p<=0:
    p=float(input("Enter Your Principle Amout : "))
    if p<=0:
        print("Principle Amount cannot Be 0 or less than ")
while r<=0:
    r=float(input("Enter Your Rate of interest : "))
    if r<=0:
        print("Principle Amount cannot Be 0 or less than ")
while t<=0:
    t=int(input("Enter Your period of time in years : "))
    if t<=0:
        print("Principle Amount cannot Be 0 or less than ")
a=p*pow((1+r/100),t)
print(f'Your amount Balance is ${a}')