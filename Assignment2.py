'''
1. Write a Python program to take two numbers from the user and:
 
* Add, subtract, multiply, divide them.
* Find their modulus and exponentiation.
* Compare them using `>`, `<`, and `==`.
'''

num1=int(input("Please enter first number "))
num2=int(input("Please enter second number "))

print(f"Sum of two numbers is {num1+num2}")
print(f"Difference of two numbers is {num1-num2}")
print(f"Multiplication of two numbers is {num1*num2}")
print(f"Division of two numbers is {num1/num2}")
print(f"Modulas of two numbers is {num1%num2}")
print(f"Exponentional of two numbers is {num1**num2}")
print(f"Comparison to check among two numbers is{num1>num2}")
print(f"comparision among two numbers is{num1<num2}")
print(f"comparision among two numbers is{num1==num2}")

'''
2. You are given a list of numbers:
 
```python
numbers = [2, 4, 6, 8, 10]
```
 
* Use a `for` loop to print each number.
* Print the square of each number.
* Print only the even numbers using a loop.

'''

python_numbers=[2,4,6,8,10]

#printing each number using for loop 
for i in python_numbers:
    print(i)

#printing square of each number

for i in python_numbers:
    print("Square of numbers is",i*i)

#Printing only even numbers 
    for i in python_numbers:
        if(i%2==0):
            print(i)



   #Question 3  
   
fruits=["apple","banana","cherry"] 
#Appending mango   
fruits.append("mango")
print(fruits)
#removing banana
fruits.remove("banana")
print(fruits)
#popping last element 
fruits.pop()
print(fruits)
fruits_two=["grape","orange"]
fruits.append(fruits_two)
print(fruits)

'''
4. Use **list comprehension** to:
 
* Generate a list of squares from 1 to 10.
* Generate a list of even numbers between 1 and 20.
* Convert a list of strings `["hi", "hello", "bye"]` to uppercase.
 
---
'''
#Generating squares from 1 to 10 

squares=[i*i for i in range(10)]
print(squares)

evennumbers=[i%2==0 for i in range(20)]
print(evennumbers)

Liststring=["hi","hello","bye"]
uppercasestring=[s.upper() for s in Liststring ]
print(uppercasestring)

'''
6. Create a dictionary:
 
```python
student = {"name": "Alice", "age": 20, "marks": 85}
```
 
* Print only the keys.
* Print only the values.
* Print all key-value pairs using `.items()`


'''
python_student={"name":"Alice",
                "age":"20",
                "marks":"85"
                }
print(python_student.keys())
print(python_student.values())
for K,V in python_student.items():

    print(K,V)
python_student["marks"]=90
python_student["grade"]="A"
python_student.pop("age")
print(python_student)
#Printing the sentence 
def greet(name):
    return f"Hello,{name}!"

print(greet("sourabha"))
print(greet("Hanuman"))
print(greet("Chinnu"))
#Square of number 
def square(num):
  return f"Squares of the number is {num*num}"

for i in range (1,5):
    print(square(i))


    def calculate(a,b,operation):
        if(operation=="+"):
            return a+b
        elif(operation=="-"):
            return a-b
        elif(operation=="*"):
            return a*b
        elif(operation=="/"):
            return a/b
        else:
            print("Please Pass Proper operation..")

sum=calculate(4,5,"+")
print(sum)
diff=calculate(10,5,"-")
print(diff)
mul=calculate(5,6,"*")
print(mul)
div=calculate(10,5,"/")
print(div)

#Lamdba Expressions 

add=lambda a,b:a+b
print(add(2,9))

result=(lambda c:(c%2 and 'odd' or 'even'))(100)
print(result)



max=lambda a,b: a if a>b else b 
print(max(10,8))
