s="open ai chat"
s=s.replace(" ","_")
print(s)

#Count the occurrence of each character
s = "statistics"
for ch in s:
    if s.index(ch) == s.find(ch):
        print(ch, ":", s.count(ch))

#Toggle the case of each character
s = "AbCdeF"
result = s.swapcase()
print(result)