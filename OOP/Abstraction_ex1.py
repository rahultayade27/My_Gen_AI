from abc import ABC,abstractmethod

class Payment(ABC):

    @abstractmethod
    def Pay(self):
        pass

class GooglPay(Payment):

    def __init__(self,amount):
        self.amount=amount
        
    def Pay(self):
       print("GooglPay amount is",self.amount)

class PhonePay(Payment):
       def __init__(self,amount):
            self.amount=amount
            
       def Pay(self):
           print("Phonepay amount is",self.amount)

p1 =GooglPay(5000)
p1.Pay()

p2 =PhonePay(3000)
p2.Pay()