s="listen"
a="silent"
if len(a)==len(s):
    for i in s:
        if s.count(i)==a.count(i):
            print("anagram")
            break
        else:
            print("not anagram")
else:
    print("not a anagram")
