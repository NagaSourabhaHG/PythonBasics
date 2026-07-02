class Student:
    def __init__(self,phy,chem,math):
        self.phy=phy
        self.chem=chem
        self.math=math
    @property
    def percentage(self):
             return (self.phy+self.chem+self.math)/3

c=Student(98,89,78)
print(c.percentage)
c.phy=87
print(c.percentage)