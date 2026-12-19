arr1 = ["a", "b", "c"]
arr2 = ["1", "2", "3", "4"]
result = []
n = max(len(arr1), len(arr2))
for i in range(n):
    if i < len(arr1):
        result.append(arr1[i])
    if i < len(arr2):
        result.append(arr2[i])
print("Result:", result)