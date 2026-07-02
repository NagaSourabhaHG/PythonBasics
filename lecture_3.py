#List
#Can store diff type of data
marks=[25,23,4,56,7,7]
print(marks)
print(type(marks))
print(marks[0])
print(len(marks))
student=["Sourabha",29,"Female","Valtech"]
print(student[2])
print(student)
student[3]="Rakuten"
print(student)
numberlist=[23,27,23,45,27,29,32,28,19,20]
print(numberlist[0:3])
print(numberlist[-4:])
print(numberlist[-1:0:-1])
print(numberlist.append(90))
print(numberlist)
#mutable means changeable
#immutable means not changeable 
#print(numberlist.sort())
#print(numberlist)
#numberlist.sort(reverse=True)
numberlist.remove(27)
print(numberlist)
numberlist.pop(2)
print(numberlist)
numberlist.insert(3,"Hello")
print(numberlist)
my_list=[10,20,30,40]
my_list.append(50)
print(my_list)
my_list.insert(1,15)
my_list.remove(30)
my_list[0]=5
print(my_list)
