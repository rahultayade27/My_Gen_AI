class Vehicle:
    def Start(self):
        print (" Ride start")

class Car(Vehicle):
    def Drive(self):
        print("car is ready for drive")

class Bike(Vehicle):
    def Ride(self):
        print("Bike is ready for Ride")

Car1= Car()
Bike1= Bike()

Car1.Start()
Car1.Drive()
Bike1.Start()
Bike1.Ride()


