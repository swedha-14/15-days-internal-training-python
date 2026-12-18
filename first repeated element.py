n=list(map(int,input().split()))
l=[]
for i in n:
    if i in l:
        print(i)
    else:
        l.append(i)

