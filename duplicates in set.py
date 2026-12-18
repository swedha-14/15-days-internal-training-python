number=list(map(int,input().split()))
list=[]
for i in number:
    if i not in list:
        list.append(i)
print(list)
set=set(list)
print(set)
