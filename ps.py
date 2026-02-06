# import math
num = int(input("Enter Number: "))
# ps = math.sqrt(num)
# if num == (ps * ps):
#     print("perfect square")
# else:
#     print("Not perfect square")

sqrt = num ** 0.5
if sqrt == int(sqrt):
    print("Perfect square")
else:
    print("Not perfect square")
