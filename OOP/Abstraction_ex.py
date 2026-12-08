from abc import ABC,abstractmethod

class Bank(ABC):

    @abstractmethod
    def IntrestRate(self):
        pass

class SBI(Bank):

    def __init__(self,IntrestRate):
        self.rate =  IntrestRate

    def IntrestRate(self):
        print("The SBI intrest rate is", self.rate)

class HDFC(Bank):

    def __init__(self,IntrestRate):
        self.rate =  IntrestRate

    def IntrestRate(self):
        print("The HDFC intrest rate is", self.rate)

DisplaySBI_Intrest = SBI(4.5)
DisplaySBI_Intrest.IntrestRate()

DisplayHDFC_Intrest = HDFC(10.5)
DisplayHDFC_Intrest.IntrestRate()
    


    

