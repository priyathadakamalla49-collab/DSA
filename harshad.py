n = int(input("Enter Number: "))
d = str(n)
sum = 0
for i in range(0,len(d)):
    sum += int(d[i])
print(sum)
if n % sum == 0:
    print("Harshad Number")
else:
    print("Not Harshad Number")
