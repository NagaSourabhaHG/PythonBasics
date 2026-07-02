class car:
    name="Mickey"

    def __init__(self,type):
        self.type=type
        print("Hello Sourabha ")
    @classmethod
    def changeName(cls,name):
        cls.name=name

    def changename(self):
     self.__class__.name="kumar"


    def printname(self):
     print("Bye bye ")


       
@staticmethod
def startTheCar():
 print("CARRRRRRRRRRR")

@staticmethod
def stopTheCar():
   print("Stop the car")


    



startTheCar()
stopTheCar()
print(car.name)
obj=car("Nano")
obj.changename()
obj.changename()
print(car.name)
car.changeName("Tavin")
obj.changeName("Teena")
print(car.name)

















    
    
        
        

        

        