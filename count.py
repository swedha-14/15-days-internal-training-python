number=list(map(int,input().split()))
unique=set(number)
count=0
for i in unique:
        count+=1
print(count)