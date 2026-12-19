#Shift all characters by 2 positions in the ASCII table
s = "HelloWorld"
result = ""
for ch in s:
    result += chr(ord(ch) + 2)
print("Original string:", s)
print("Shifted string:", result)