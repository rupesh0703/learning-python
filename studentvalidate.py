user_name=input("Enter your UserName : ")

if len(user_name)>12 :
    print( f"{user_name} {len(user_name)} is below 12") 
elif not user_name.find(" ")==-1:
    print("User name connot contain spaces")
elif user_name.isalpha()==False:
    print("only alphabets letters")
else:
    print(f"welcome {user_name}")
