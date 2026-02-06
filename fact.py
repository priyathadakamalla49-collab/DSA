n = int(input("Enter Number:"))
fact = 1
# for i in range(1,n+1):
#     fact *= i
# print(fact)

while n != 0:
    fact *= n
    n-=1
print(fact)
