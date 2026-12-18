# Linear Search is a searching algorithm that checks each element one by one until it finds the target element or reaches the end of the list.

# numbers = [15, 25, 35, 45, 55, 65]
# target = 45
# found = False
# for i in range(len(numbers)):
#   if target==numbers[i]:
#     print("Element Found", i)
#     found = True
#     break

# if found == False:
#   print("Element not Found")


# Exercise 2 – Search an element that doesn't exist

# numbers = [10, 20, 30, 40, 50]
# target = 70
# found = False
# for i in range(len(numbers)):
#   if target == numbers[i]:
#     print("Element found in ", i)
#     found = True
#     break

# if found == False:
#   print("Element not Found")

# Exercise 3 – Find the first occurrence

# numbers = [10, 20, 30, 20, 40, 20, 50]
# target = 20
# found = False
# for i in range(len(numbers)):
#   if target == numbers[i]:
#     print("Element found at index: ", i)
#     found = True
#     break
# if found == False:
#   print("Element does not found")

# Exercise 4 – Find the last occurrence

# numbers = [10, 20, 30, 20, 40, 20, 50]
# target = 20
# found = False
# store = 0
# for i in range(len(numbers)):
#   if target == numbers[i]:
#     store = i
#     found = True

# if found == False:
#   print("Element not Found")

# print("Element Found at index: ", store)

# Exercise 5 – Count occurrences

# numbers = [10, 20, 30, 20, 40, 20, 50]
# target = 20
# count = 0

# for i in range(len(numbers)):
#   if target == numbers[i]:
#     count = count + 1

# print("Count: ", count)

# Exercise 6 – Linear Search using a function

def linear_search(numbers , target):
  for i in range(len(numbers)):
    if numbers[i] == target:
      return i
  return -1

numbers = [5, 15, 25, 35, 45, 55]
target = 35
result = linear_search(numbers, target)

if result != -1:
  print("Element found in: ", result)
else:
  print("Element not found")