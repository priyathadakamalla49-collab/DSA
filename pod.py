n = int(input("Enter Number:"))
d = str(n)
prod = 1
# for i in range(0,len(d)):
#     prod *= int(d[i])
i = 0
while i < len(d):
    prod *= int(d[i])
    i+=1

print(prod)