text = input("Enter your message: ")
cipher = ''
for char in text:
    if not char.isalpha():
        continue
    char = char.upper()
    code = ord(char) + 1
    if code > ord('Z'):
        code = ord('A')
    cipher += chr(code)

print(cipher)

#asks the user for one line of text to encrypt;
#asks the user for a shift value (an integer number from the range 1..25 - 
#note: you should force the user to enter a valid shift value (don't give up and don't let bad data fool you!)
#prints out the encoded text.
m =input("Enter text: ")
cipher = ""
shift = int(input("Enter a number from 1 to 25: "))
if shift>25 or shift<1:
    print("Pls eneter a number within the given range.")
else:
    for char in text:
        if not char.isalpha():
            continue
        char = char.upper()
        code = ord(char) + shift
        if code > ord('Z'):
            code = ord('A')
        cipher += chr(code)

print(cipher)
