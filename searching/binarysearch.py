# Binary Search is a searching algorithm that finds an element by repeatedly dividing a sorted list into two halves.
# Instead of checking every element, it checks the middle element and eliminates half of the remaining elements.

# def binary_search(numbers, target):
#     low = 0
#     high = len(numbers) - 1
#     while low <= high:
#         mid = (low + high) // 2
#         if numbers[mid] == target:
#             return mid
#         elif target > numbers[mid]:
#             low = mid + 1
#         else:gre
#             high = mid - 1
#     return -1

# numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90]
# target = 70
# result = binary_search(numbers, target)
# print(result)

# exercise 1

# numbers = [5, 10, 15, 20, 25, 30, 35, 40, 45]
# target = 10

# def  search(numbers, target):
#   low = 0
#   high = len(numbers) -1

#   while low<=high:
#     mid = (low+high)//2
#     if numbers[mid] == target:
#       return mid
#     elif target > numbers[mid]:
#       low = mid +1
#     else:
#       high = mid - 1
#   return -1

# result = search(numbers, target)
# print(result)

# numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90]
# target = 80

# def b_search(numbers, target):
#   low = 0
#   high = len(numbers)-1
#   while low <= high:
#     mid = (low+high)//2
#     if numbers[mid] == target:
#       return mid
#     elif target > numbers[mid]:
#       low = mid+1
#     else:
#       high = mid-1
#   return -1

# result = b_search(numbers, target)

# print("Result: ", result)

# Exercise 3 – Find an element that does not exist
# numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90]
# target = 35
# def b_search(numbers, target):
#   low = 0
#   high=len(numbers)-1
#   while low<=high:
#     mid = (low+high)//2
#     if numbers[mid]==target:
#       return mid
#     elif target>numbers[mid]:
#       low = mid+1
#     else:
#       high = mid - 1
#   return -1

# result = b_search(numbers, target)
# print("Result: ", result)

# Next: Exercise 4 – Find the first occurrence

# numbers = [10, 20, 20, 20, 30, 40, 50]
# target = 20

# def b_search(numbers, target):
#   low = 0
#   high = len(numbers)-1
#   count = -1
#   while low<=high:
#     mid = (low+high)//2
#     if numbers[mid]==target:
#       count = mid
#       high = mid -1 
#     elif target>numbers[mid]:
#       low = mid+1
#     else:
#       high = mid - 1
#   return count


# result = b_search(numbers, target)
# print("First occurrence:", result)


# find last occurance
# numbers = [10, 20, 20, 20, 30, 40, 50]
# target = 20


# def b_search(numbers, target):
#   low = 0
#   high = len(numbers)-1
#   count = -1
#   while low<=high:
#     mid = (low+high)//2
#     if numbers[mid]==target:
#       count = mid
#       low = mid +1 
#     elif target>numbers[mid]:
#       low = mid+1
#     else:
#       high = mid - 1
#   return count


# result = b_search(numbers, target)
# print("Last+ occurrence:", result)

# Count occurrences using Binary Search

# numbers = [10, 20, 20, 20, 20, 30, 50]
# target = 20

# def b_search(numbers, target):
#   low = 0
#   high = len(numbers)-1
#   count = 0
#   lastindex = -1
#   firstindex = -1
#   while low<=high:
#     mid = (low+high)//2
#     if numbers[mid]==target:
#       lastindex = mid
#       low = mid +1 
#     elif target>numbers[mid]:
#       low = mid+1
#     else:
#       high = mid - 1

#   low = 0
#   high = len(numbers)-1
#   while low<=high:
#     mid = (low+high)//2
#     if numbers[mid]==target:
#       firstindex = mid
#       high = mid -1 
#     elif target>numbers[mid]:
#       low = mid+1
#     else:
#       high = mid - 1
#   if firstindex == -1:
#     return 0
#   count = lastindex - firstindex +1
#   return count
# result = b_search(numbers, target)
# print("Count occurrence:", result)