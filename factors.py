n = int(input("Enter Number: "))
f = ""
# for i in range(1,n+1):
#     if n % i == 0:
#         f += str(i)
# print(f)
i = 1
while i <= n :
    if n % i == 0:
        f += str(i)
    i += 1
print(f)