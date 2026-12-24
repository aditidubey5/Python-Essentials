#Use a list to manage a shopping list dynamically.
l = ["Milk", "Eggs", "Bread"]
l.append("Tomatoes")
print(l)

#how to sort a list.
scores = [88, 92, 75, 100, 89]
scores.sort()
print(scores)

#Identify the most expensive product in a list.
prices = [299, 159, 499, 120, 349]
m = max(prices)
print(m)

#Count how often words appear in a sentence using a dictionary.
words = "Python is great and Python is fun"
freq = {}
for s in words.split():
    if s in freq:
        freq[s]+=1
    else:
        freq[s]=1
print(freq)

#Store and retrieve student grades using a dictionary.
students = {"Sarah" : "A",
            "Manny" : "A+",
            "Steve" : "C"}
print(students["Sarah"])

#Use sets to find common elements between two groups.
python = {"Alice", "Rose", "David", "Alexis"}
java = {"Moira", "Dwight", "Angela", "Alice", "David"}
print(python.intersection(java))

#Use a set to find unique words in a text.
text = "Python is amazing and Python is powerful"
tx = set(text.split())
print(tx)

