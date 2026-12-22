# An array is a data structure used to store multiple elements in a single variable.

# numbers = [5, 10, 15, 20, 25]

# print(numbers[2])
# numbers[1] = 100
# numbers.append(30)
# numbers.insert(2,12)
# numbers.remove(20)

# print(numbers)


# Array Traversal
# numbers = [12, 25, 8, 40, 15, 60, 3]
# largest = numbers[0]
# count = 0
# summ = 0

# for i in numbers:
#   count = count +1 
#   summ = summ + i
#   if i > largest:
#     largest = i

#   print(i)

# print("Count: ", count)
# print("Sum: ", summ)
# print("Largest: ", largest)


# Find the smallest element
# numbers = [45, 12, 78, 5, 34, 9, 60]
# smallest = numbers[0]
# for i in numbers:
#   if i < smallest:
#     smallest = i
# print(smallest)

# Count even and odd numbers
# numbers = [12, 7, 8, 15, 20, 33, 42, 51]
# even = 0
# odd = 0
# for i in numbers:
#   if i%2==0:
#     even = even + 1
#   else :
#     odd = odd + 1
# print("Even: ",even)
# print("Odd: ",odd)

# Reverse an Array

# numbers = [10, 20, 30, 40, 50]
# reversed_numbers = []
# for i in range(len(numbers)-1,-1,-1):
#   reversed_numbers.append(numbers[i])
# print(reversed_numbers)

#Two pointer technique
# numbers = [10,20,30,40,50]
# left = 0
# right = len(numbers)-1

# while left<right:
#   numbers[left] ,numbers[right] = numbers[right], numbers[left]
#   left = left +1
#   right = right -1

# print(numbers)

# numbers = [5, 10, 15, 20, 25, 30]
# left = 0
# right = len(numbers)-1
# while left<right:
#   numbers[left], numbers[right] = numbers[right], numbers[left]
#   left = left +1
#   right = right -1

# print(numbers)

# Exercise - Two Sum

# numbers = [2, 7, 11, 15, 20, 25]
# target = 26

# left = 0
# right = len(numbers)-1
# while left <= right:
#   summ = numbers[left] + numbers[right]
#   if summ == target:
#     print("Answer found")
#     print("Numbers: ", numbers[left], "and", numbers[right])
#     print("Indices: ", left, "and", right)
#     break
#   elif summ < target: 
#     left = left+1
#   else:
#     right = right -1

# print(summ)


# Write a function called two_sum() that:

# numbers = [2, 4, 6, 8, 10, 12]
# target = 14 
# def two_sum(numbers, target):
#   left = 0
#   right = len(numbers)-1
#   while left<right:
#     summ = numbers[left] + numbers[right]
#     if summ == target:
#       print("Answer Found")
#       return left,right
#     elif summ < target:
#       left = left +1
#     else:
#       right = right -1
#   return -1

# result = two_sum(numbers, target)
# print(result)


# Lesson: Finding Duplicate Elements in an Array
# numbers = [5, 10, 15, 10, 20, 5, 25, 30, 15]
# seen = set()

# for i in numbers:
#   if i in seen:
#     print("Duplicates: ", i)
#   else:
#     seen.add(i)

# Remove Duplicates from an Array
# numbers = [10, 20, 10, 30, 20, 40, 50, 30]

# seen = set()
# lists = [] 
# for i in numbers:
#   if i in seen:
#     continue
#   else:
#     lists.append(i)
#     seen.add(i)
# print(lists)

# Find the Second-Largest Element
# numbers = [10, 25, 5, 40, 30, 40, 15]
# largest = numbers[0]
# second = largest
# for i in numbers:
#   if largest < i:
#     second = largest
#     largest = i
#   elif i > second and i!=largest:
#     second = i

# print(second)

# Move Zeros to the End
# numbers = [0, 10, 0, 20, 30, 0, 40]

# index = 0

# for i in range(len(numbers)):
#     if numbers[i] != 0:
#         numbers[index] = numbers[i]
#         index += 1

# while index < len(numbers):
#     numbers[index] = 0
#     index += 1

# print(numbers)

#Rotate an Array
# numbers = [10, 20, 30, 40, 50]
# a = numbers[-1]

# for i in range(len(numbers) -1, 0, -1):
#     numbers[i] = numbers[i-1]

# numbers[0] = a
# print(numbers)

# Find the Missing Number

# numbers = [1, 2, 3, 5, 6]
# summ = 0

# for i in range(7):
#   summ += i

# excepted = 0
# for i in numbers:
#   excepted +=  i

# missing = excepted - summ
# print("missing", missing)

# Find the maximum difference

# numbers = [7, 1, 5, 3, 6, 4]
# sub = 0
# maxi = 0
# for i in range(len(numbers)):
#   for j in range(i+1, len(numbers)):
#     sub = numbers[i]-numbers[j]
#     if sub > maxi:
#       maxi = sub

# print("Maximum: ", maxi)