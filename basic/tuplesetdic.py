#A tuple is similar to a list, but you cannot change its elements after creation.

numbers = (10,20,30,40)
print(numbers)
print(numbers[0])
print(numbers[-1])

#A set stores unique elements. Duplicate values are automatically removed

numbers = {10,20,30,40,40}
numbers.add(40)
numbers.remove(20)
print(numbers)

a = {10, 20, 30}
b = {20, 30, 40}

print(a & b)

#A dictionary stores information as key-value pairs.

student = {
  "name": "Atul",
  "age":21,
  "course": "MCA"
}
print(student["name"])
print(student["age"])

student["city"] = "Nurpur"

student["name"] = "Atul Dadwal"

student.pop("course")

for key, value in student.items():
  print(key,value)


#Practice
employee = {
  "name": "Atul",
  "salary": 25000,
  "department": "IT"
}

print(employee["name"])
employee["salary"] = 30000
employee["experience"] = 1
employee.pop("department")
print(employee)


#mini challenge

student = {
  "name": "Atul",
  "age": 21,
  "course": "MCA"
}
student["city"] = "Nurpur"
for k,v in student.items():
  print(k,v)