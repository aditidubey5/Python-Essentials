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

def arm(n):
    if n<0:
        return False
    digits = str(n)
    l = len(digits)
    total = sum(int(digit)**l for digit in digits)
    return total==n
print(arm(153))

#EXCEPTIONS
#accept three arguments: a prompt, a low acceptable limit, and a high acceptable limit;
#if the user enters a string that is not an integer value, the function should emit the message 
#Error: wrong input, and ask the user to input the value again;
#if the user enters a number which falls outside the specified range, the function should 
#emit the message Error: the value is not within permitted range (min..max) and ask the user to input the value again;
#if the input value is valid, return it as a result.

def num(prompt, low, high):
    while True:
       try:
           val = int(input(prompt))
           if val>=low and val<=high:
               return val
           print(f"Error: not within range {low} and {high}")
       except ValueError:
           print("Error: wrong input")
v = num("Enter a number from -10 to 10: ", -10, 10)
print("The number is: ", v)