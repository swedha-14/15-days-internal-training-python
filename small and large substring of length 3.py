s = "welcometojava"
substrings = []
for i in range(len(s) - 2):
    substrings.append(s[i:i+3])
print("Smallest substring:", min(substrings))
print("Largest substring:", max(substrings))

#Check whether a string starts with a vowel and ends with a consonants = "Abcdef"

vowels = "aeiouAEIOU"
if s[0] in vowels and s[-1].isalpha() and s[-1] not in vowels:
    print("Starts with a vowel and ends with a consonant")
else:
    print("Condition not satisfied")