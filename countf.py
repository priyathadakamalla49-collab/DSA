n = int(input("Enter number:"))
count = 0
# for i in range(1,n+1):
#     if n % i == 0:
#         count += 1
# print(count)
i = 1
while i <= n:
    if n % i == 0:
        count += 1
    i += 1
print(count)