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

#use a list as your storage (just like we did with the stack)
#put() should append elements to the beginning of the list, 
#while get() should remove the elements from the end of the list;
#define a new exception named QueueError (choose an exception to derive it from) 
#and raise it when get() tries to operate on an empty list.
class QueueError(IndexError):
    pass

class Queue:
    def __init__(self):
        self.__queue = []

    def put(self, val):
        self.__queue.append(val)

    def get(self):
        if len(self.__queue) > 0:
            val = self.__queue[0]
            del self.__queue[0]
            return val
        else:
            raise QueueError


que = Queue()
que.put(1)
que.put(2)
que.put(3)
try:
    for i in range(4):
        print(que.get())
except QueueError:     #specifically catches queue error
    print("Queue Error")