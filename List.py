# empty list

# my_list = []
# print(my_list)

# # list of integer
# numbers = [10, 20, 30, 40, 50]
# print(numbers)

# # List of strings
# names = ["Aman", "Sinha", "Tech", "Mahindra"]
# print(names)

# # List of mixed data types
# data = [10, "Aman", 56.78, True, False]
# print(data)

# # append
# numbers = [10, 20, 30]
# numbers.append(40)
# print(numbers)

# students = ["Aman", "Rahul", "Kailash", "Sriram"]

# print(students[0])
# print(students[1])
# print(students[2])
# print(students[3])

# negative indexing
# print(students[-1])
# print(students[-2])
# print(students[-3])
# print(students[-4])

# List Slicing
# numbers = [10, 20, 30, 40, 50, 60]
# print(numbers[::2])
# print(students[0:2])

# Reverse a list using slicing
# numbers = [10, 20, 30, 40, 50]
# print(numbers[::-1])

# list are mutable
numbers = [10, 20, 30]
numbers[0] = 100
print(numbers)

# A. append()
# The append() method adds one element at the end of the list.

# students = ["Aman", "Rahul", "Rohit"]
# students.append("Priya")
# print(students)

# numbers = [10, 20, 30]
# numbers.append([40, 50])
# print(numbers) 


# The extend() 
# method adds multiple elements from an iterable to the end of an existing list

# numbers = [10,20,30]
# numbers.extend([40,50])
# print(numbers)

# insert
# list.insert(index, element)

# students = ["Aman", "Rahul", "Rohit"]
# students.insert(0, "Priya")
# print(students)

# remove
# numbers = [10, 20, 30, 40, 50]
# numbers.remove(20)
# print(numbers)

# pop - By default, pop() removes the last element.

# numbers = [10, 20, 30, 40, 60]
# result = numbers.pop()
# print(result)
# print(numbers)

# clear - clear() method removes all elements from a list.

# numbers = [10, 20, 30, 40, 50]
# numbers.clear()
# print(numbers)

# index - index() method returns the position of the first occurence of an element 

# numbers = [10, 20, 30, 40, 50]
# print(numbers.index(30))

# count - count() method returns how many times an element appears in a list.

# numbers = [10, 20, 30, 10, 40, 40, 50, 30]
# print(numbers.count(10))

# count for multiple no in a list

numbers = [10, 20, 30, 10, 40, 40, 50, 30]
targets = [10, 40]

counts = {n: numbers.count(n) for n in targets}
print(counts)