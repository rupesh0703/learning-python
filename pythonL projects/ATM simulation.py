balance=0
def show():
  print("===== ATM MENU =====")
  print("1. Check Balance (B)")
  print("2. Deposit (D)")
  print("3. Withdraw (W)")
  print("4. Exit (X)")
def check_balance():
    return balance
def deposit(amount):
    global balance
    balance+=amount
    return balance

def withdraw(amount):
    global balance
    if am>balance:
        print("Insuffient Balance")
    else:
        balance-=amount
        return balance
while True:
    show()
    user=input("Enter Your Choise: ").lower()
    if user=="x":
        print("Bye Take Care")
        break
    elif user=="b":
        print("------Balance------")
        print(f"Account balance is = {check_balance()}")
        print("-------------------")
    elif user=="d":
        am=int(input("Enter the amount to deposit : "))
        deposit(am)
    elif user=="w":
        am=int(input("Enter the amount to withdraw : "))
        withdraw(am)
    else:
        print("Invalid Input")


