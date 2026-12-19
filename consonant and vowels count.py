s="Technology"
low=s.lower()
vowels="aeiou"
count=0
for i in low:
    if i in vowels:
        count+=1
print("vowels:",count)
print("consonant:",len(s)-count)
