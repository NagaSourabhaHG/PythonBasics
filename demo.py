a=10
b=0
try:
  print(a/b)
except Exception as e:
  print("You cannot divide a number by 0")
  print(e)
  print("Sourabhaa")
finally:
  print("resource closed")

  f=open("demo.txt","r")
  data=f.read()
  print(data)