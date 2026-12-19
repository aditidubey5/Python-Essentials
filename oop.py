class Stack:
    def __init__(self):
        self.__stk = []

    def push(self, val):
        self.__stk.append(val)

    def pop(self):
        val = self.__stk[-1]
        del self.__stk[-1]
        return val

#counting elements
#inheritance
class CountingStack(Stack):
    def __init__(self):
        Stack.__init__(self)
        self.__counter = 0

    def get_counter(self):
        return self.__counter

    def pop(self):
        self.__counter+=1
        return Stack.pop(self)

stk = CountingStack()
for i in range(100):
    stk.push(i)
    stk.pop()
print(stk.get_counter())

print("\n")

#use a list as your storage (just like we did with the stack)
#put() should append elements to the beginning of the list, 
#while get() should remove the elements from the end of the list;
#define a new exception named QueueError (choose an exception to derive it from) 
#and raise it when get() tries to operate on an empty list.
class QueueError(IndexError):
    pass

class Queue:
    def __init__(self):
        self._queue = []     #single underscore means it's for internal use but child can access it.

    def put(self, val):
        self._queue.append(val)

    def get(self):
        if len(self._queue) > 0:
            val = self._queue[0]
            del self._queue[0]
            return val
        else:
            raise QueueError

class SuperQueue(Queue):
    def isEmpty(self):
        if len(self._queue)==0:
            return True
        else:
            return False

que = SuperQueue(Queue)
que.put(1)
que.put(2)
que.put(3)
#try:
for i in range(4):
        if not que.isEmpty():
            print(que.get())
        else:
            print("Queue empty")

print("\n")

#except QueueError:     #specifically catches queue error
#    print("Queue Error")

#Instance Variable:

class ExampleClass:
    def __init__(self, val = 1):
        self.first = val

    def set_second(self, val):
        self.second = val


example_object_1 = ExampleClass()
example_object_2 = ExampleClass(2)

example_object_2.set_second(3)

example_object_3 = ExampleClass(4)
example_object_3.third = 5

print(example_object_1.__dict__)
print(example_object_2.__dict__)
print(example_object_3.__dict__)

print("\n")

#Class variable
#aren't shown in an object's __dict__
#always presents the same value in all class instances
class ExampleClass:
    counter = 0
    def __init__(self, val = 1):
        self.__first = val
        ExampleClass.counter += 1


example_object_1 = ExampleClass()
example_object_2 = ExampleClass(2)
example_object_3 = ExampleClass(4)

print(example_object_1.__dict__, example_object_1.counter)
print(example_object_2.__dict__, example_object_2.counter)
print(example_object_3.__dict__, example_object_3.counter)

print("\n")

#Difference between class variable and instance variables
class ExampleClass:
    varia = 1     #class variable
    def __init__(self, val):
        ExampleClass.varia = val    #in case of self.varia(instance variable):
#o/p will be: varia: 1, varia: 1, varia: 2 respectively.


print(ExampleClass.__dict__)     #gives varia: 1
example_object = ExampleClass(2)

print(ExampleClass.__dict__)     #gives varia: 2
print(example_object.__dict__)   #gives {} empty dictionary since an instance variable was never defined.


