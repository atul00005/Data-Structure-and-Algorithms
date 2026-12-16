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

for i in range(1,6):
  for j in range(1,5-i):
    print(" ",end="")
  for k in range(1,2*i-1):
    print("*",end="")
  print()
