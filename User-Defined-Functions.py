#Define a function ExtractEven(List) to return all even number from a list. Example l1[1,2,3,4,5,6] method should return [2,4,6].
l = [1,2,3,4,5,6,8]
def even(l):
    for i in l:
        if i%2==0:
            print(i, end=" ")
print(even(l))

#Write a function that returns add, sub, mul and division of two numbers.
def math(a, b):
    print("Sum:", a+b)
    print("Sub:", a-b)
    print("Mul:", a*b)
    print("Div:", a/b)
math(10, 5)

#Define a user defined function to find area of circle or triangle. 
#If one parameter is passed the given function finds the area of circle, 
#if two parameters are passed the same function finds the area of triangle. You have to 
#defined only one parameterized function which accepts either one parameters or two parameters to find area.
def area(a, b=None):
    if b is None:
        return 3.14*a*a
    else:
        return 0.5*a*b
print("Area of circle:", area(5))
print("Area of triangle:", area(5, 10))

#Write a program to find largest number using variable length argument. 
#(if two parameters are passed it will find largest of two, 
#if three passed it will find largest of 3 and so on …)
def maximum(*args):
    print(max(args))
maximum(3, 5, 7, 10, 13, 890)

#6.	Implement a program to demonstrate **kwargs
def test(a=10, b=20):
    print(a,b)
test()
test(30)
test(30, 50)

#Write a program to print Fibonacci series upto n using recursion
def fib(n):
    if n<=1:
        return n
    return fib(n-1) + fib(n-2)
n=5
for i in range(n):
    print(fib(i), end=" ")    

#pattern : star pyramid
def star(n):
    for i in range(n):
        for j in range(n-i):
            print(" ", end="")

        for k in range(1, 2*i):
            print("*", end="")
        print()

star(4)

#pattern : letter pyramid
def alp(n):
    alph = 65
    for i in range(n):
        print(" " * (n-i), end=" ")
        for j in range(i+1):
            print(chr(alph), end=" ")
            alph+=1
        alph = 65
        print()
alp(4)

#prime number:
n = int(input("Enter a number:"))
def prime(n):
    if n<=1:
        print("Not prime.")
    else:
        for i in range(2, n):
            if n%i==0:
                print("Not prime.")
                break
        else:
            print("Prime number.")
prime(n)

#Factors
def fac(n):
    for i in range(1, n+1):
        if n%i==0:
            print(i, end=" ")
fac(n)

#Reverse
def rev(n):
    return int(str(n)[::-1])
print("Reverse:", rev(n))

def multiply_all(*args):
    prod = 1
    for i in args:
        prod*=i
    return prod
print(multiply_all(2, 3))             
print(multiply_all(2, 3, 4, 5))       
print(multiply_all(10))               
print(multiply_all(5, -2, 3))         
print(multiply_all(7, 0, 9))