#A list is used to store multiple values inside a single variable.
numbers = [10,20,30,40,50]
print(numbers)

print(numbers[0])

numbers[1] = 200
print(numbers)

numbers.append(60)
numbers.insert(6,70)
numbers.extend([80,90])
print(numbers)

#removing elements
numbers.remove(30)
numbers.pop()
print(numbers)


#exercise 
num = [10,20,30,40,50]
print(num[0])
print(num[4])
num[-2] = 100
print(num)
num.append(60)
print(num)

# looping the list

numbers = [2,4,6,8,10]
for num in numbers:
    print(num)

#Find the sum of a list

series = [10,20,30,40,50]
sum=0
for s in series:
    sum = sum + s

print(sum)

#Find the largest number

numbers = [12, 45, 7, 89, 34, 22]
largest = numbers[0]
for n in numbers:
    if n > largest:
        largest = n
    else:
        pass
print(largest)


# Count even and odd numbers
numbers = [10, 15, 22, 33, 40, 51, 60]
even = 0
odd = 0
for n in numbers:
    if n%2==0:
        even = even +1
    else:
        odd = odd +1

print("Even: ", even)
print("Odd: ", odd)

#Find the smallest number
numberss = [45, 12, 78, 3, 56, 9, 21]
smallest = numberss[0]
for s in numberss:
    if s < smallest:
        smallest = s
    else:
        pass

print(smallest)

#Reverse a list without reverse()
numbers = [10, 20, 30, 40, 50]
reversed_list = []
for n in range(len(numbers)-1,-1,-1):
    reversed_list.append(numbers[n])

print(reversed_list)

#practice Challenge
p = [10,20,30,40,50]
p.append(60)
p.insert(1,15)
p.remove(30)
p.pop()
p.sort(reverse=True)

print(len(p))
