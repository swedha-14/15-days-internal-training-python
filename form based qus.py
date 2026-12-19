s="mysore"
vowels="aeiou"
for i in s:
    if i not in vowels:
        print(i)
sum=0
for i in s:
    ascii=ord(i)
    print(ascii)
    sum+=ascii
if sum%4==0 and sum%5==0:
    print(sum)
else:
    print("NA")


