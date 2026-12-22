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


#Timer

def two(val):
    s = str(val)
    if len(s) == 1:
        s = '0' + s
    return s

class Timer:
    def __init__(self, sec=0, min=0, hrs=0):
        self.__sec = sec
        self.__min = min
        self.__hrs = hrs

    def __str__(self):     #__str__ must always return a string. using print will give TypeError
        return two(self.__sec) + ":" + \
               two(self.__min) + ":" + \
               two(self.__hrs) 

    def next(self):
        self.__sec +=1
        if self.__sec > 59:
            self.__sec = 0
            self.__min +=1
            if self._min > 59:
                self.__min = 0
                self.__hrs +=1
                if self.__hrs > 23:
                    self.__hrs = 0

    def prev(self):
        self.__sec -=1
        if self.__sec < 0:
            self.__sec = 59
            self.__min -=1
            if self.__min < 0:
                self.__min = 59
                self.__hrs -=1
                if self.__hrs < 0:
                    self.hrs = 23


timer = Timer(23, 59, 59)
print(timer)
timer.next()
print(timer)
timer.prev()
print(timer)

print("\n")

