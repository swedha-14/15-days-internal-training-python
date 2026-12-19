s="management"
l=""
for i in s:
    if i not in l:
        count=0
        for j in s:
            if i==j:
                count+=1
        l+=i
        if count>1:
            print("tie")
            break
