s = "abcabcbb"
max_length = 0
for i in range(len(s)):
    temp = ""
    for j in range(i, len(s)):
        if s[j] in temp:
            break
        temp += s[j]
    if len(temp) > max_length:
        max_length = len(temp)
print("Longest substring length:", max_length)