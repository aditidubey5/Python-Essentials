#Even or Odd
number = int(input("Enter a number:"))
if (number%2)==0:
    print(f"{number} is even")
else:
    print(f"{number} is odd")

#Largest Number
a = int(input("Enter num 1:"))
b = int(input("Enter num 2:"))
c = int(input("Enter num 3:"))
if a>b and a>c:
    print(f"{a} is the greatest number")
elif b>a and b>c:
    print(f"{b} is the greatest number")
else:
    print(f"{c} is the greatest number")

#Leap year
y = int(input("Enter year:"))
if y%400 == 0:
    print("Leap year!")
elif y%4 == 0 and y%100 != 0:
    print("Leap year!")
else:
    print("Not a leap year.")

#Print numbers from 1 to n
n = int(input("Enter a number:"))
for i in range(1, n+1):
    print(i, end = " ")

#Print even numbers upto n
for i in range(1, n+1):
    if i%2==0:
        print(i, end = " ")

#Sum 
sum = 0
for i in range(1, n+1):
    sum += i
print("Sum:", sum)

#Factorial
fact = 1
if n == 0:
    print("Factorial is 1")
else:
    for i in range(1, n+1):
        fact = fact*i
print("Factorial is:", fact)

#Reverse
n = int(input("Enter a number:"))
r = 0
while n>0:
    num = n%10
    r = r*10 + num
    n = n//10
print("Reversed number:", r)

#Multiplication Table
n = int(input("Enter a number:"))
for i in range(1, 11):
    print(f"{n} * {i} = ", n*i)

#Count digits
n = str(input("Enter a number:"))
print("Length:", len(n))

#Fibonacci
n = int(input("Enter a number:"))
a, b = 0,1
for i in range(n):
    print(a, end=" ")
    a, b = b, a+b