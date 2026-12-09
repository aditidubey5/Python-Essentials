#1.	Write a program to write 1-20 numbers in a file & display same to the user.
f = open("numbers.txt", "w")
for i in range(1, 21):
    f.write(str(i))
    f.write(" ")
print("Numbers written\n")
f.close()

#2.	Write a program to copy contents (your details) of one file to 
# another file and display contents of both the files.
f1 = open("numbers.txt", "r")
f2 = open("Copy.txt", "w")
for line in f1:
    f2.write(line)
print("Copied\n")
f2.close()
f1.close()

#3.	Write a python script to continue writing to a file until user 
# enters choice as y and then on user input n stop writing and read the file and 
# count words in the text file those are ending with alphabet "e".
f = open("numbers.txt", "w")
ch='y'
while(ch=='y'):
    line = input("Enter a line\n")
    f.write(line+"\n")
    ch = input("Enter y to continue writing and n to stop\n")
f.close()
c=0
f = open("numbers.txt", "r")
words = f.read().split()
for w in words:
    if w[-1]=='e':
        c+=1
print("Count of words ending in e:", c)
f.close()

#4.	Write a python script to count the number of lines from a text file which is 
# not starting with an alphabet "T".
f = open("fun.txt", "r")
t=0
for line in f:
    if line[0]=='T':
        t+=1
print("Count:", t)

#5.	Write a python script to delete the specified line giving the line number from the text file.
fr = open("fun.txt", "r")
lines = fr.readlines()
p = 1

fw = open("fun.txt", "w")
n = int(input("Enter the line number:"))
for line in lines:
    if p!=n:
        fw.write(line)
    p+=1
fr.close()
fw.close()

#7.	1. Create a new file named student_grades.txt
#2. Write the following student records to the file, each on a new line:
#  1, Alisha Nair, Science, A+
#  2, Tanay Bhagat, Commerce, B+
#  3, Vidhi Kohli, Commerce, A-
#  4, Manav Gera, Arts, B
#  5, Sahil Patil, Science, C+
#Each record should be in the format: ID, Name, Stream, Grade
#3. Read and display one record at a time.
#4. Update Tanay’s stream to Arts.
#5. Append a new record.
#6. Display the current file pointer position and close the file.
 
f = open("student_grades.txt", "w")
f.write("ID: 1, Name: Alisha Nair, Stream: Science, Grade: A+\n")
f.write("ID: 2, Name: Tanay Bhagat, Stream: Commerce, Grade: B+\n")
f.write("ID: 3, Name: Vidhi Kohli, Stream: Commerce, Grade: A-\n")
f.write("ID: 4, Name: Manav Gera, Stream: Arts, Grade: B\n")
f.write("ID: 5, Name: Sahil Patil, Stream: Science, Grade: C+\n")
f.close()
fr = open("student_grades.txt", "r")
print(fr.read())
fr.seek(0)
lines = fr.readlines()
fr.close()
upd = []
for line in lines:
    if "Tanay" in line:
        line = line.replace("Stream: Commerce", "Stream: Arts")
    upd.append(line)
fu = open("student_grades.txt", "w")
fu.writelines(upd)
fu.close()
fa = open("student_grades.txt", "a")
fa.write("ID: 6, Name: Sia Sharma, Stream: Science, Grade: A+\n")
print("Pointer at:", fa.tell())
fa.close()

#Write a Python program to perform file handling operations.
#1. Accept the names and marks of 5 students from the user.
#2. Store the details in a file named students.txt.
#3. Read the file and display all student records.
#4. Calculate and display the average marks.
#5. Display the name of the student who scored the highest marks.
f = open("students.txt", "w")
m=[]
for i in range(5):
    name = input(f"Enter name of student{i+1}: ")
    marks = int(input(f"Enter marks for {name}: "))
    m.append(marks)
    f.write(f"{name}: {marks}\n")
f.close()
fr = open("students.txt", "r")
print(fr.readlines())
fr.close()
sum1 = sum(m)
avg = sum1/5
print("Average:", avg)
mx = max(m)
print(mx)
f1 = open("students.txt", "r")
for line in f1:
    name, marks = line.split(":")
    if int(marks.strip()) == mx:
        print("Student:", name)
f1.close()

#Write a Python program to maintain employee salary records using a file named employee.txt.
#1. Accept the name and salary of 5 employees and store them in the file.
#2. Read the file and display all employee records.
#3. Find and display the employee receiving the highest salary.
#4. Calculate the average salary.
#5. Append a new employee record to the existing file without deleting previous records.

f = open("employee.txt", "w")
sal = []
for i in range(5):
    name = input(f"Enter name of employee{i+1}: ")
    salary = int(input(f"Enter salary of {name}: "))
    sal.append(salary)
    f.write(f"{name}: {salary}\n")
f.close()

fr = open("employee.txt", "r")
print(fr.read())
fr.seek(0)
ms = max(sal)
for line in fr:
    name, salary = line.split(":")
    if int(salary.strip())==ms:
        print("Employee:", name)
fr.close()
s = sum(sal)
avg = s/5
print("Average salary:", avg)
fa = open("employee.txt", "a")
fa.write("f: 400\n")
fa.close()