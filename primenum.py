n = int(input("Enter Number: "))
p = 0
# for i in range(1,n+1):
#     if n % i == 0:
#         p += 1
i = 1
while i <= n:
    if n % i == 0:
        p += 1
    i += 1
if p == 2:
    print("Prime")
else:
    print("Not Prime")