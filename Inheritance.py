class Car:
    colour="blue"
    @staticmethod
    def start():
        print("starting the car")
    @staticmethod
    def stop():
        print("stopping the car")

class Toyota(Car):
    def __init__(self,brand):
        self.brand=brand
    colour="black"
    print("Abc")
a=Toyota("kl")
Toyota.start()
Toyota.stop()
a.start()
a.stop()
print(a.colour)
a=Car()
print(a.colour)
class Fortuner(Toyota):
    def __init__(self,type):
        self.type=type
h=Fortuner("Diesel")
h.start()
