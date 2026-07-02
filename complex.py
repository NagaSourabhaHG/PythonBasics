class complexNum:
    def __init__(self,real,img):
        self.real=real
        self.img=img

    def showNumber(self):
       print(self.real,"i+",self.img,"j")
    def __add__(self,num1):
        newreal=self.real+num1.real
        newcompl=self.img+num1.img
        return complexNum(newreal,newcompl)


a=complexNum(2,3)
print(a.real)
print(a.img)
a.showNumber()
num1=complexNum(1,2)
num2=complexNum(3,4)
num1.showNumber()
num2.showNumber()
# a=num1.addComplex(num2)
# a.showNumber()
num3=num1+num2
num3.showNumber()
     
