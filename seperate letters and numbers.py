#Separate letters and numbers into two strings
s = "level12345"
letters = ""
numbers = ""
for ch in s:
    if ch.isalpha():
        letters += ch
    elif ch.isdigit():
        numbers += ch
print("Letters:", letters)
print("Numbers:", numbers)

#Find all substrings of a string
s = "abc"
print("All substrings:")
for i in range(len(s)):
    for j in range(i + 1, len(s) + 1):
        print(s[i:j])