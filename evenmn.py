m = int(input("ENter m: "))
n = int(input("Enter n: "))
prime = ""
# for i in range(m,n+1):
#     if i % 2 == 0:
#         prime += str(i)
# print(prime)

while m <= n:
    if m % 2 == 0:
        prime += str(m)
    m += 1
print(prime)

