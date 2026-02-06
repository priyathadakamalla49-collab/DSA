m = int(input("Enter m: "))
n = int(input("Enter n: "))
odd = ""
# for i in range(m,n+1):
#     if i % 2 != 0:
#         odd+= str(i)
# print(odd)

while m <= n:
    if m % 2 != 0:
        odd += str(m)
    m += 1
print(odd)