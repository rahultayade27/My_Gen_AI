class Animal:
    def __init__(self,Name):
        self.Name=Name

    def ShowName(self):
        print("The Animal name is " +  self.Name)

class Dog(Animal):
    def Bark(self):
        print("Dog is barking")

Dog1= Dog("Dog")

Dog1.ShowName()
Dog1.Bark()
    