# for i in range(1,100):
#     print(i)
# for i in range(100,0,-1):
#         print(i)

# num=int(input("Please enter a number"))
# for i in range(1,11):
#         print(num*i)

       
# num=6
# sum=0
# for i in range (1,num+1):
#         sum+=i

# print(sum)

number=int(input("Please enter a number"))
# i=1
# sum=1
# while(i<=number):
#     sum=sum*i
#     i+=1
# print(sum)
fact=1

for i in range(1,number+1):
    fact=fact*i
print(fact)

def print_msg():
    print("Hello World")

output=print_msg()
print(output)

def averageOfNum(num1,num2,num3):
    return (num1+num2+num3)/3

output=averageOfNum(2,19,98)
print(output)


def lengthOfList(list):
 print(len(list))

a=[1,2,3,4,5]
lengthOfList(a)

def printFactorial(num):
   i=1
   fact=1
   while(i<=num):
      fact*=i
      i+=1

   print(fact)
printFactorial(8)  


def converter(Amount):
   return Amount*83
Rupees=converter(73)
print(Rupees)

def checksNum(num):
   if(num%2==0):
      print("EVEN")
   else:
      print("ODD")
checksNum(2)
checksNum(87)
checksNum(98)
  