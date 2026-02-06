# 153 = 1 ** 3 + 5 ** 3 + 3 ** 3
n = int(input("Enter Num: "))
d = str(n)
a = 0
# for i in range(0,len(d)):
#     a += int(d[i]) ** int(len(d))
i = 0
while i < len(d):
    a += int(d[i]) ** int(len(d))
    i += 1
print(a)
if a == n:
    print("Armstrong")
else:
    print("Not armstrong")
