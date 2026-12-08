#Write map function to return a list of numbers which are square of first 10 Fibonacci numbers. 
def fib(n):
    if n<=1:
        return n
    return fib(n-1) + fib(n-2)
n = 10
l=[]
for i in range(10):
    l.append(fib(i))
print(l)
def sqr(x):
    return x*x
print(list(map(sqr,l)))

#Write a lambda function for adding 26 to its argument, 
#also create a lambda function that multiplies argument x with argument y and print the result.
t = lambda x: x+26
print(t(6))
m = lambda x,y: x*y
print(m(10, 5))

#A twitter database is given in which we have username and tweets.
users = [ {"username": 'seema', "tweets": ["i love chocolate", "i am a student"]},
{"username": 'arush', "tweets": []}, {"username": 'kumal', "tweets": ["India", "Python"]}, {"username": 'sam', "tweets": []}, {"username": 'lokesh', "tweets": ["i am good"]}, ]
#i) Filter out Users which don’t have any tweets/Inactive Users
#ii)  Filter inactive users with just username in uppercase.
#iii)  Return a new list with the string “your name is” + name, 
#but only if length of name is bigger than 4 using map , filter and Lambda
tw = list(filter(lambda u: len(u["tweets"])==0, users))
print(tw)
up = list(map(lambda u: u["username"].upper(), tw))
print(up)
names = ["aditi", "priya", "sunny", "sam", "siddharth"]
f = filter(lambda st: len(st)>4, names)
res = list(map(lambda st: "your name is " + st, f))
print(res)

