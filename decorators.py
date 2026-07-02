class Student:
    def __init__(self,name,age,percent):
        self.name=name
        self.__age=age
        self.__percent=percent
    @property # Here @property decorator acts a getter which is used to fetch the values of the attributes
    def agePercent(self):
        return print(f"Age of the student is{self.__age},and percent is{self.__percent}")
    @agePercent.setter
    def agePercent(self,list):
        self.__age=list[0]
        self.__percent=list[1]
    @agePercent.deleter
    def agePercent(self):
         del self.__age
    
s=Student("Anu",29,80)
print(s.name)
# print(s.age)
# print(s.percentage)
s.agePercent
s.agePercent=[32,76]
s.agePercent
del s.agePercent
s.agePercent