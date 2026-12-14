p=0
r=0
t=0
while True:
    p=float(input("Enter Your Principle Amout : "))
    if p<0:
        print("Principle Amount cannot less than ")
    else:
        break
while True:
    r=float(input("Enter Your Rate of interest : "))
    if r<0:
        print("Principle Amount cannot less than ")
    else:
        break
while True:
    t=int(input("Enter Your period of time in years : "))
    if t<0:
        print("Principle Amount cannot less than ")
    else:
        break
a=p*pow((1+r/100),t)
print(f'Your amount Balance is ${a} in {t} years')