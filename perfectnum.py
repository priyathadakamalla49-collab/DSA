# perfect num = factors addition (6 - 1 + 2 + 3)
n = int(input("Enter Number: "))
sum = 0
# for i in range(1,n):
#     if n % i == 0:
#         sum += i
i = 1
while i < n:
    if n % i == 0:
        sum += i
    i += 1
if sum == n:
    print("Perfect Number")
else:
    print("Not Perfect Number")