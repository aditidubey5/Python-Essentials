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

#Weeker

class WeekDayError(Exception):
    pass

class Weeker:
    __names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

    def __init__(self, day):
        try:
            self.current = Weeker.__names.index(day)
        except ValueError:
            raise WeekDayError

    def __str__(self):
        return Weeker.__names[self.__current]

    def add(self, n):
        self.__current = (self.__current + n) % 7

    def sub(self, n):
        self.__current = (self.__current - n) % 7

try:
    weekday = Weeker('Mon')
    print(weekday)
    weekday.add(15)
    print(weekday)
    weekday.sub(23)
    print(weekday)
    weekday = Weeker('Monday')
except WeekDayError:
    print("Sorry, I can't serve your request.")

print("\n")


#Plane
import math

class Point:

    def __init__(self, x=0.0, y=0.0):
        self.__x = x
        self.__y = y

    def getx(self):
        return self.__x

    def gety(self):
        return self.__y

    def distance_from_xy(self, x, y):
        return math.hypot(abs(self.__x - x), abs(self.__y - y))

    def distance_from_point(self, point):
        return self.distance_from_xy(point.getx(), point.gety())


point1 = Point(0, 0)
point2 = Point(1, 1)
print(point1.distance_from_point(point2))
print(point2.distance_from_xy(2, 0))

print("\n")

#Triangle

class Triangle:

    def __init__(self, v1, v2, v3):
        self.__v1 = v1     #v1, v2, v3 are point objs not side lengths
        self.__v2 = v2
        self.__v3  =v3

    def perimeter(self):
        s1 = self.__v1.distance_from_point(self.__v2)
        s2 = self.__v2.distance_from_point(self.__v3)
        s3 = self.__v3.distance_from_point(self.__v1)
        return s1 + s2 + s3

triangle = Triangle(Point(0, 0), Point(1, 0), Point(0, 1))
print(triangle.perimeter())