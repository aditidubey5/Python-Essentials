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

class Snake:
    pass
 
 
class Python(Snake):
    pass
 
 
print(Python.__name__, 'is a', Snake.__name__)
print(Python.__bases__[0].__name__, 'can be', Python.__name__)   #name of the first parent class
#__bases__ is a built-in tuple containing parent classes
#can only be used on classes not instances. 
