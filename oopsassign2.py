class Account:
    def __init__(self,bal,accntno):
        self.bal=bal
        self.accntno=accntno
    def debit(self,amount):
       print("Amount debitted is  ",self.bal-amount)
       print(self.bal)
      
    def credit(self,amount):
        print("Amount credited is  ",self.bal+amount)
        print(self.bal)
       
    def balance(self):
        print(self.bal)
         

a=Account(10000,12)
a.debit(100)
a.credit(100)
a.credit(200)
a.balance()
