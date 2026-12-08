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