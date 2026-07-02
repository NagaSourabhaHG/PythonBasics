print("Hello")
print('Hello world')

#a=10

#print(type(a))

#print(float(a))

#print(type(a))

b="Hello"
c=10



print(f" sourabha {b} {c}")
#print(f"{a} , {b}, {c + int(d)}')

a=b=c="hello"

print(a)
print(b)
print(c)


'''
Assign multiple values to multiple vars with different data type and print all these vars in single license
 
a -> str
b -> float
c -> int
d -> some in string but while printing it should convert to int
do Arithmetic operation for c and d
'''

a="hello"
b=10.0
c=12
d="23"

print(f"{a} {b} {c} int{d}")


# name=input("enter your name ")
# print("Name is ",name)
# age=int(input("enter your age "))
# print("Age is ",age)
# print(type(age))
# marks=int(input("Enter the marks "))
# print("marks is ",marks)
# print(type(marks))


# 
# sizeOfSquare=float(input("Enter the size of the area"))
# print("Area of the square is ",sizeOfSquare*sizeOfSquare)

# num1=float(input("Enter first a number "))
# num2=float(input("Enter second a number  "))

# print("Average of the two numbers is " ,(num1+num2)/2)


# num1=int(input("Enter a number "))
# num2=int(input("Enter a number "))
# print(num1>num2)


#/n is used to  print the string in 2 lines 
str1="My name is NagaSourabha \nI am working in valtech"
print(str1)
#/t is used to give a tab space and then print the string 
str2="My name is NagaSourabha \tI am working in valtech"
print(str2)

str1="hello"
str2="world"
print(str1,str2)
print(str1+str2)
len1=len(str1)
print(len1)
str1="testing"

str1=str1[1:4]#esti
#Slicing means breaking a string it mainly starts with starting letter index and ends with ending letter index-1
print(str1)
# ch=str1[0]
# print(ch)
# print(type(ch))

str1="Studying python"
print(str1.replace("python","JAVA"))

String="sourabha is working in Valtech"

print(String.capitalize())
print(String)

str_one="I am from Hassan and I stay in Bng and I work in Valtech"
print(str_one.count("from"))
print(str_one.count("I"))

# user_input=input("please enter your name  ")
# print(len(user_input))

string_ne="$$SHSHS%%$$NSJBDGAKKDND$$"
print("Number of time $ has occured is  ",string_ne.count("$"))

str_exp="Mango"
#start:stop:step
print(str_exp[::-1])


light="red"

if(light=="Green"):
    print("GOO!")
elif(light=="red"):
    print("STOP")
elif(light=="orange"):
    print("GET READY")
else:
    print("LIGHT IS BROKEN ")


#Printing the grade 
marks =int(input("Please input student marks  "))

if(marks>=90):
    print("Grade of the student is ","A")
elif(marks<90 and marks>80):
    print("Grade of the student is ","B")
elif(marks<80 and marks>=70):
    print("Grade of the student is ","C")
elif(marks<70):
    print("Grade of the student is ","D")


    
number=int(input("Please enter a number"))

if((number%2)==0):
        print("Number is even")
else:
        print("Number is not even ")


num1=23
num2=24
num3=90

if(num1>num2 and num1>num3):
     print("Greatest number is  ",num1)
elif(num2>num3):
     print("Greatest number is ",num2)
else:
     print("Greatest number is ",num3)


     n=int(input("Please enter a number "))

     if(n%7==0):
          print(n,"is a multiple of 7")
     else:
          print(n,"is not a multiple of 7")

