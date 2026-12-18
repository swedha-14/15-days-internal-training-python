
a = {10, 20, 30, 40}
b = {30, 40, 50, 60}
# Add
a.add(70)
print("Add:",a)
# Update
a.update([80, 90])
print("Update:",a)
# Remove
a.remove(20)
print("Remove:",a)
# Discard
b.discard(100)
print("Discard:",b)
# Copy
c = a.copy()
print("Copy:",c)
# Pop
a.pop()
print("Pop:",a)
# Set operatins
print("Intersection:",a&b)
print("Union:", a | b)
print("Difference:", a - b)
print("Symmetric Difference:",a^b)
# Subset
print("Subset:", a.issubset(b))
# Superset
print("Superset:",a.issuperset(b))
# Disjoint
print("Disjoint:",a.isdisjoint(b))

# Backup before clearing
backup = a.copy()

# Clear
a.clear()

print("Set A:", a)
print("Length of A:", len(a))
print("Backup set:", backup)
