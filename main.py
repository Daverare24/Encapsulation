#private var and private method

class A:
    __privvar = 27
    def __privatemeth(self):
        print("I am a private method")

    def pub(self):
        print("The values of private meth is: ",A.__privvar)

obj1 = A()
obj1.pub()
#obj1.__privar()