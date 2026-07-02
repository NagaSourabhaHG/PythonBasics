'''
lease complete assignments before tomorrow's session
1. **List and Slicing:** Create a list of 10 numbers. Write Python code to: * Print the first 3 elements. * Print the last 4 elements. * Reverse the list using slicing.
--- 2. **Tuple and Indexing:** You are given a tuple of fruits: ```python fruits = ("apple", "banana", "cherry", "orange", "grapes", "mango") ``` * Print the fruit at index `2`. * Print the last two fruits using slicing. * Convert the tuple into a list, add one more fruit `"kiwi"`, and convert it back to a tuple.
--- 3. **Dictionary Operations:** Create a dictionary to store the names and marks of 3 students. Example: ```python {"Alice": 85, "Bob": 78, "Charlie": 92} ``` * Print the marks of `"Bob"`. * Add a new student `"David": 88`. * Update `"Alice"`'s marks to 90. * Print all keys and values separately.
--- 4. **For Loop on Strings:** Write a Python program to take a string from the user. Using a `for` loop: * Print each character on a new line. * Count how many vowels are in the string. * Create a new string that contains only the consonants.
--- 5. **Mixed Question (Lists + Dictionary + Loop):** You have a list of words: ```python words = ["apple", "banana", "cherry", "date", "apple", "banana", "apple"] ``` * Count how many times each word appears using a dictionary. * Print the word that appears the most. * Slice the list to print only the first 5 words.

'''

#Question 1 
l=[1,2,3,4,5,6,7,8,9,10]
#Printing first 3 elements 
print(l[:3])
#Printing last 4 elements 
print(l[-4:])
#Reversing the list using slicing 
print("Reversing the list using slicing")
print(l[::-1])


#Question2 

python_fruits = ("apple", "banana", "cherry", "orange", "grapes", "mango")

#Printing the fruit at index 2 
print(python_fruits[2])

print(python_fruits[4:])
#Convert tuple into the list and add one more fruit "kiwi"&convert back to tuple
fruits_list=list(python_fruits)
print(fruits_list)
fruits_list.append("kiwi")
fruits=tuple(fruits_list)
print(fruits)

#Question3 

python_dict={"Alice": 85, "Bob": 78, "Charlie": 92}
#printing the marks of Bob
print("Marks of Bob")
print(python_dict.get("Bob"))
#Adding a new student David 
python_dict["David"]=88
#Updating Alice marks to 90
python_dict["Alice"]=90
#Printing keys and values separately 
for key,value in python_dict.items():
    print(key,value)

    print(python_dict.keys)
    print(python_dict.values)

#Question 4 
#Taking a string from the user 
userinput=input("Enter the String  ")
#Printing each character in userinput
for character in userinput:
    print(character)
 #Printing count of vowels in the string
vowels="AEIOUaeiou"
count=0
for c in userinput:
        if c in vowels:
            count+=1
            print(count)
    #create a new string with only consonents

for c in userinput:
     if c in vowels:
          userinput=userinput.replace(c,"")
          print("output string without vowels is  "+userinput)


#Question 5

python_words = ["apple", "banana", "cherry", "date", "apple", "banana", "apple"]

freq={ele :python_words.count(ele) for ele in python_words}
print(freq)

#Maximum occured word is 
#print(max(freq,key=python_words.count))
#Slicing the list to print first 5 words 
print(python_words[0:6])

str_exp="Mango"
print(str_exp[-1:0])