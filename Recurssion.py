def fact(n):
 if(n==0 or n==1):
        return 1
 else:
        return n*fact(n-1)

f=fact(9)
print(f)

def sum(n):
     if(n==0) :
          return 0
     return  n+sum(n-1)      


s=sum(10)
print(s)

def printList(list,index=0):
     if(index==len(list)):
          return
     print(list[index])
     printList(list,index+1)
#      i=0
#      while(i<=len(list)-1):
#           print(list[i])
#           i+=1

Heros=["Chotabheem","tom","jerry"]
printList(Heros)

s="sourabha"
i=len(s)-1
while(i>=0):
     print(s[i])
     i-=1
     