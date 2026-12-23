countrys={"India":"New Delhi",
          "China":"Beijing",
          "Usa":"Washington"
          }
while True:
    p=input("Do you want to add(press A) or know(press K,X to exit)  : ")
    if p.lower()=="x" or "":
        break
    elif p.lower()=="a":
        a=input("Enter the country name : ")
        b=input("Enter the country capital : ")
        countrys.update({a:b})
        
    elif p.lower()=="k":
        k=input("Enter The Country Name to Know the capital : ")
        print(countrys.get(k.capitalize()))
        break

d=input("You want the full country list (type y ) (exit x)k : ")
if d.lower()=="y":
    for full,value in countrys.items() :
        print(f"{full} : {value}")


        


