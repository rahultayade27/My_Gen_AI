class MobileShop:
    def __init__(self,BrandName:str,Model:str,price:int,AndroidVersion:int):
       self.BrandName=BrandName
       self.Model=Model
       self.price=price
       self.AndroidVersion=AndroidVersion

    def MobileDetails(self):
        return (f"{self.BrandName},{self.Model},{self.price},{self.AndroidVersion}")


Mobile1= MobileShop("Samsung","Galaxy A7",15000,14)
Mobile2= MobileShop("OnePlus","node7",18000,15)
Mobile3= MobileShop("Motorola","edge60",25000,17)
Mobile4= MobileShop("Xiomi","7s pro",10000,10)


print(Mobile1.MobileDetails())

print(Mobile2.MobileDetails())

print(Mobile3.MobileDetails())

print(Mobile4.MobileDetails())
        