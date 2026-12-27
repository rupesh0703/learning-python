# class Laptop:
#     def __init__(self,brand,processor,ram,price):
#         self.brand=brand
#         self.processor=processor
#         self.ram=ram
#         self.price=price
# lap1=Laptop("asus","intel","8gb",65000)
# lap2=Laptop("acer","Amd","8gb",95000)
# print(lap1.brand)
# print(lap1.processor)
# print(lap1.ram)
# print(lap1.price)
# print(lap2.brand)
# print(lap2.processor)
# print(lap2.ram)
# print(lap2.price)

             # instance method

class Mobile:
    def __init__(self,brand,pricing):
        self.brand=brand
        self.pricing=pricing

    def show_details(self):
        print(self.brand)
        print(self.pricing)
    
ph1=Mobile("Apple",880000)
ph2=Mobile("Samsung",100000) 
ph1.show_details()
ph2.show_details()
