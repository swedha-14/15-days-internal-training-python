arr = ["hello", "world", "code", "java"]
result = [arr[0]]
for i in range(1, len(arr)):
    previous = arr[i-1]
    current = arr[i]
    if previous[-1].lower() in "aeiou":
        current = current + str(len(previous))
    elif previous[-1].isalpha():
        current = str(len(current)) + current
    elif previous[-1].isdigit():
        current = current[::-1]
    result.append(current)
print("Result:", result)