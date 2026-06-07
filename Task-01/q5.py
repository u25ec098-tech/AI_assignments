string = input("Enter a string: ")
ustring = string.upper()
count = 0

for letter in ustring:
    if (ord(letter) == 65 or ord(letter) == 69 or ord(letter) == 73 or ord(letter) == 79 or ord(letter) == 85):
        count += 1

print(f"Total no. of vowels: {count}")