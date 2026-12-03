"""Declare variables for an instructor’s name, the number of students in a Python class,
and the course name.
• Print them using a formatted string."""

name = str(input("Enter your name: "))
num = int(input("Enter number of students: "))
course = str(input("Enter course name: "))

print(f"The instructor is {name}, there are {num} students in the {course} class!")

"""Swap the values of students_morning = 15 and students_evening = 25 without using
an extra variable."""

students_morning = 15
students_evening = 25
students_morning = students_morning^students_evening #XOR approach
students_evening = students_morning^students_evening
students_morning = students_morning^students_evening
print(students_morning, students_evening)

"""Assign values to three variables representing the number of Python, Java, and AI students
in a single line."""

Python = 30, Java = 25, AI = 70

"""Declare different types of variables: an integer (age), a float (course rating), and a
string (course name).
• Use type() to check their data types."""

age = 19
rating = 4.5
name = "Python"
print(type(age), type(rating), type(name))


"""Declare three separate string variables: instructor, academy name, and slogan.
• Concatenate them to form a full sentence.
• Print the combined string."""

i = "instructor"
academy = "NMIMS"
slogan = "Learning Python is fun."

print("The " + i + " at " + academy + " says: " + slogan)