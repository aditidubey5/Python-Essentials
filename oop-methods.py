class Classy:
    def method(self):
        print("method")


obj = Classy()
obj.method()

class Sample:
    def __init__(self):
        self.name = Sample.__name__     #this attribute uses the class name, it dne on the object
    def myself(self):               
        print("My name is " + self.name + " living in a " + Sample.__module__)
#Writing obj.__name__ throws an AttributeError (unless you use type(obj).__name__
 
obj = Sample()
obj.myself()