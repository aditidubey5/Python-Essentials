#Palindrome
"""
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

#Date
#asks the user her/his birthday (in the format YYYYMMDD, or YYYYDDMM, or MMDDYYYY – actually, the order of the digits doesn't matter)
#outputs the Digit of Life for the date.
date = input("Enter your birthday as YYYYMMDD, or YYYYDDMM, or MMDDYYYY: ")
while len(date) > 1:
    total = 0
    for i in date:
        total += int(i)
    date = str(total)
print(date)

#Find a Word
#are the characters comprising the first string hidden inside the second string?
c1 = input("Enter string: ")
c2 = input("Enter string 2: ")
count=0
for i in c1:
    if i in c2:
        count+=1
if count==len(c1):
    print("Yes")
else:
    print("No")
"""
#Extract the domain name from an email address.
email = "example23@gmail.com"
domain = email.split("@")[1]
print(domain)

#Count how many times a specific word appears in customer reviews.
rev = "The quality of the product is great. quality is so good. love the quality"
count = 0
for i in rev.split():
    if i.lower() == "quality":
        count+=1
print("Count:", count)