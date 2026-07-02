class Order:
    def __init__(self,item,price):
        self.item=item
        self.price=price
    def __gt__(self,od2):
        if(self.price>od2.price):
            return True
        else:
            False

od1=Order("chips",100)
od2=Order("Fries",30)
od3=Order("Cake",200)
print(od2>od3)