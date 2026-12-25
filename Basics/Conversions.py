#String and Integer
num = int(input("Enter integer: "))
l = str(input("Enter string: "))

num = str(num)
l = int(l)

print(num, type(num))
print(l, type(l))


#Float and Integer
i = int(input("Enter integer: "))
f = float(input("Enter float number: "))

i = float(i)
f = int(f)
print(i, type(i))
print(f, type(f))


#Boolean and Integer
i = int(input("Enter an integer: "))
b = bool(input("Enter a boolean value: "))

i = bool(i)
if b=="true" or b=="True":
    b = 1
elif b=="false" or b=="False":
    b = 0

print(i, type(i))
print(b, type(b))


#List and Strings
s = str(input("Enter a sentence: "))

s = s.split()
print(s)
s = " ".join(s)
print(s)


#Dictionary keys & values to a List
d = {1: "hi",
     2: "yes",
     3: "no"}
dl = []
k = []
v = []

dl += d.items()
print(dl)

k += d.keys()
print(k)

v += d.values()
print(v)