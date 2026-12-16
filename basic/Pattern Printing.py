# *
# **
# ***
# ****
# *****
# for i in range(1,6):
#   for j in range(1,i+1):
#     print("*",end="")
#   print()

# *****
# ****
# ***
# **
# *
# for i in range(1,6):
#   for j in range(1,7-i):
#     print("*", end="")
#   print()

# 1
# 12
# 123
# 1234
# 12345
# for i in range(1,6):
#   for j in range(1,i+1):
#     print(j,end="")
#   print()

# 12345
# 1234
# 123
# 12
# 1

# for i in range(1,6):
#   for j in range(1,7-i):
#     print(j,end="")
#   print()

#     *
#    **
#   ***
#  ****
# *****

# for i in range(1,6):
#   for j in range(1,5-i):
#     print(" ",end="")
#   for k in range(1,i+1):
#     print("*",end="")
#   print()

#     *
#    ***
#   *****
#  *******
# *********

# for i in range(1,6):
#   for j in range(1,5-i):
#     print(" ",end="")
#   for k in range(1,2*i-1):
#     print("*",end="")
#   print()


# *********
#  *******
#   *****
#    ***
#     *

# for i in range(1,6):
#   for s in range(1,i):
#     print(" ", end="")
#   for ss in range(2*(5-i)+1):
#     print("*",end="")
#   print()

#     *
#    ***
#   *****
#  *******
# *********
#  *******
#   *****
#    ***
#     *

# for i in range(1,6):
#   for s in range(1,6-i):
#     print(" ",end="")
#   for st in range(0,2*i-1):
#     print("*", end="")
#   print()
# for i in range(1,5):
#   for s in range(1,i+1):
#     print(" ",end="")
#   for st in range(1,2*(5-i)):
#     print("*",end="")
#   print()


# *****
# *   *
# *   *
# *   *
# *****

# n = int(input("Enter the Numbers: "))
# for i in range(1,n+1):
#   for j in range(1,n+1):
#     if i==1 or i ==n or j ==1 or j==n:
#       print("*",end="")
#     else:
#       print(" ",end="")
#   print()

# *
# **
# * *
# *  *
# *****

# n = int(input("Enter the number: "))
# for i in range(1,n+1):
#   for j in range(1,i+1):
#     if j==1 or i==j or i==n:
#       print("*",end="")
#     else:
#       print(" ",end="")
#   print()

# *        *
# **      **
# ***    ***
# ****  ****
# **********
# ****  ****
# ***    ***
# **      **
# *        *

for i in range(1,6):
  for j in range(1,i+1):
    print("*",end="")
  for s in range(1,2*(5-i)):
    print(" ",end="")
  for j in range(1,i+1):
    print("*",end="")
  print()
for i in range(1,5):
  for j in range(1,6-i):
    print("*",end="")
  for s in range(1,2*i):
    print(" ",end="")
  for j in range(1,6-i):
    print("*",end="")
  print()