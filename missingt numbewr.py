numbers = set(map(int, input().split()))
n = len(numbers) + 1
expected = n * (n + 1)//2
actual = 0
for i in numbers:
    actual += i
missing = expected - actual
print(missing)