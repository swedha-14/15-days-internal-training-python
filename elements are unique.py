string=input()
s=""
ct=0
for char in string:
    if char not in s:
        ct+=1
        s+=char
if ct==len(string):
    print('all the char are unique')
else:
    print("not all the elements are unique")

