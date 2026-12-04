#Define and call
def greet():
    print("Hello!")

greet()

#with parameters
def welcome(name):
    print(f"Hello, {name}")

welcome("Aditi")

#Returns a value
def square(num):
    return num*num

print("Square:", square(5))

#Default Parameter
def hello(name="Student"):
    print("hello, ", name)
hello("alex")
hello()

#Global variable
marks = 98
def score():
    print("Marks:", marks)
score()

#Local variable - will cause error if accessed outside
def result():
    s = 78
    print("Marks:", s)
result()

#Recursion
def fact(n):
    if n==0 or n==1:
        return 1
    else:
        return n*fact(n-1)
print("Factorial is:", fact(5))

#Multiple return values
def calc(x, y):
    sum = x+y
    prod = x*y
    return sum, prod
s, p = calc(5, 10)
print("Sum:", s)
print("Product:", p)