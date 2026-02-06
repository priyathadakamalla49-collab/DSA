m = int(input("Enter m: "))
n = int(input("Enter n: "))
prod = 1
# for i in range(m,n+1):
#     prod *= i
while m <= n:
    prod *= m
    m += 1
print(prod)