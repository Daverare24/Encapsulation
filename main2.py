class Computer:
    def __init__(self):
        self.__price = 900

    def display(self):
        print("The self price is", self.__price)

    def set_price(self, price):
        self.__price = price


c1 = Computer()
c1.display()  


c1.__price = 1200
c1.display()  
c1.set_price(1000)
c1.display() 