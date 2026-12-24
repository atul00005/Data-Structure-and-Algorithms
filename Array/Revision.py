#----------------------Beginner Problem---------------
# Problem 1 – Find the sum of array elements
# numbers = [12, 25, 8, 15, 20]
# summ = 0
# for i in range(len(numbers)):
#   summ = summ + numbers[i]
# print(summ)

# Problem 2 – Count Even and Odd Numbers
# numbers = [12, 7, 8, 15, 20, 33, 40, 9]
# even = 0
# odd = 0
# for i in range(len(numbers)):
#   if numbers[i] %2 == 0:
#     even +=1
#   else:
#     odd +=1
# print(even)
# print(odd)

# Problem 3 – Find the Largest and Smallest Element
# numbers = [45, 12, 78, 23, 9, 56, 34]
# largest = numbers[0]
# smallest = numbers[0]
# for i in range(len(numbers)):
#   if largest < numbers[i]:
#     largest = numbers[i]
#   if smallest > numbers[i]:
#     smallest = numbers[i]
# print(largest)
# print(smallest)

# Problem 4 – Reverse an Array
# numbers = [10, 20, 30, 40, 50, 60]
# r = []
# for i in range(len(numbers)-1,-1,-1):
#   r.append(numbers[i])
# print(r)

# Problem 5 – Search an Element in an Array
# numbers = [15, 25, 35, 45, 55, 65, 75]
# target = 55
# found = False
# def rr(numbers, target):
#   for i in range(len(numbers)):
#     if target == numbers[i]:
#       return i
#   return -1

# result = rr(numbers, target)
# print(result)

#--------------Intermediate Problem---------------------------
# Problem 6 – Find the Second-Smallest Distinct Element
# numbers = [25, 10, 40, 5, 30, 5, 15]
# smallest = numbers[0]
# second = float("inf")
# for i in range(len(numbers)):
#   if smallest > numbers[i]:
#     second = smallest
#     smallest = numbers[i]
#   elif numbers[i]<second and numbers[i]!=smallest:
#     second = numbers[i]
# print("Smallest: ", smallest)
# print("Second Smallest: ", second)

# Problem 7 – Remove Duplicates Without Using set()
# numbers = [10, 20, 10, 30, 20, 40, 50, 30]
# l = []
# for i in numbers:
#   if i not in l:
#     l.append(i)
# print(l)

# Problem 8 – Find all pairs with a given sum
# numbers = [2, 4, 3, 5, 7, 8, 1]
# target = 9
# for i in range(len(numbers)):
#   for j in range(i+1, len(numbers)):
#     if numbers[i] + numbers[j] ==target:
#       print(numbers[i],numbers[j])

# Problem 9 – Move all negative numbers to the beginning
# numbers = [10, -5, 20, -8, 15, -3, 7]
# positive = []
# negative = []
# for i in range(len(numbers)):
#   if numbers[i] < 0:
#     negative.append(numbers[i])
#   else:
#     positive.append(numbers[i])

# result = negative + positive
# print(result)

# Problem 10 – Rotate an array left by K positions
# numbers = [10, 20, 30, 40, 50]
# k = 2
# first = numbers[:k]
# remaining = numbers[k:]
# result = remaining + first
# print(result)