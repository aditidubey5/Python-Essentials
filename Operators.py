#Arithmetic Operations
a = int(input("Enter a number: "))
b = int(input("Enter a number: "))
print("Addition: ", a+b)
print("Subtracion: ", a-b)
print("Multiplication: ", a*b)
print("Divison: ", a/b)
print("Remainder: ", a%b)

#Comparison Operators
print(a>b)
print(a<b)
print(a==b)
print(a>=b)
print(a<=b)
print(a!=b)

#Logical Operators
print(True or False)
print(True and False)
print(not True)
print(not False)

#Assignment Operators
num = int(input("Enter initial value: "))
num+=5
print("+=: ", num)
num-=5
print("-=: ", num)
num*=5
print("*=: ", num)
num/=5
print("/=: ", num)
num%=5
print("%=: ", num)

#Bitwise Operators
print("a&b = ", a&b)
print("a|b = ", a|b)
print("a^b = ", a^b)
print("a<<b = ", a<<b)
print("a>>b = ", a>>b)