string=input()
s=set()
for char in string:
    if char not in s and char.isalpha():
        s.add(char)

if len(s) == 26:
    print("Pangram")
else:
    print("Not Pangram")
