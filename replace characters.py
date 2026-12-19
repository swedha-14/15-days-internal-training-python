s = "hello"
indices = [1, 3]
replacement = "*"
l = list(s)
for i in indices:
    l[i] = replacement
result = "".join(l)
print("Result:", result)