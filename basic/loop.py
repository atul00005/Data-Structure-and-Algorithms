# for loop is used when you waant to iterate over a sequence or repeat something a known number of times

for i in range(0,6):
  print(i)


# print even number from 2 to 20
for i in range(2,11,2):
  print(i)

# A while loop executes as long as a condition is true.

i = 1

while i<=5:
  print(i)
  i = i+1

#Program 1: Print numbers from 1 to 10
for i in range(1,11):
  print(i)

#Program 2: Calculate the sum of numbers from 1 to 10
total = 0
for i in range(1,11):
  total = total +i

print(total)

#Program 3: Multiplication table
num = 5
for i in range(1,11):
  print(num ,"x",i,"=",num*i)

#Program 4: Reverse counting using while loop
i = 10
while i>=1:
  print(i)
  i = i-1


#Bonus challenge : print the pattern using a loop

for i in range(1,6):
    print("*"*i)

#Factorial 
num = int(input("Enter the Number: "))
fact = 1
while num>=1:
  fact = num*fact 
  num = num - 1
print(fact)