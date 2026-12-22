set1 = {1,3,"hi", 4.5}
# print(type(set1))

# set was unordered
set1.add('Bye')

set1.update(["abc", "efg", "cde"])

set1.remove("hi")

# discard means your code run safely
set1.discard("abc")

set1.clear()

# arbitrary element
# x = set1.pop()
# print(x)
# print(set1)

set1 = {1,2,3}
set2 = {3,4,5}

print(set1.union(set2))
print(set1.intersection(set2))
print(set1.difference(set2))