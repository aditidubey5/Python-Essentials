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


#Palindrome
st = input("Enter a string: ")
if st.lower() == st[::-1].lower():
    print("It is a palindrome.")
else:
    print("It is not a palindrome.")

#Anagram
#asks the user for two separate texts;
#checks whether, the entered texts are anagrams and prints the result.

s1 = input("Enter string 1: ")
s2 = input("Enter string 2: ")
c=0
for i in s1.lower().strip():
    if i in s2.lower().strip():
        c+=1
if c==len(s2):
    print("It is an anagram.")
else:
    print("It is not an anagram.")

#asks the user her/his birthday (in the format YYYYMMDD, or YYYYDDMM, or MMDDYYYY – actually, the order of the digits doesn't matter)
#outputs the Digit of Life for the date.
date = input("Enter your birthday as YYYYMMDD, or YYYYDDMM, or MMDDYYYY: ")
while len(date) > 1:
    total = 0
    for i in date:
        total += int(i)
    date = str(total)

print(date)