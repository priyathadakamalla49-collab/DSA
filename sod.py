n = int(input("Enter Number:"))
d = str(n)
sum = 0
# for i in range(0,len(d)):
#     sum += int(d[i])
i = 0
while i < len(d):
    sum += int(d[i])
    i += 1 
print(sum) 