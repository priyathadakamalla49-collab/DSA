# n = int(input("Enter Number: "))
# d = str(n)
# sum = 0
# for i in range(0,len(d)):
#     v = int(d[i])
#     fact = 1
#     for j in range(1,v + 1):
#         fact *= j
#     sum += fact
# print(sum)
# if sum == n:
#     print("Strong Number")
# else:
#     print("Not Strong Number")


n = int(input("Enter Number: "))
d = str(n)
sum = 0
for i in range(0,len(d)):
    v = int(d[i])
    j = 1
    fact = 1
    while j <= v:
        fact *= j
        j += 1
    sum += fact
print(sum)
if sum == n:
    print("Strong Number")
else:
    print("Not a Strong number")