n = int(input("Enter number: "))
s = n ** 2
digit = str(s)
sum = 0
# for i in range(0,len(digit)):
#     sum += int(digit[i])
i = 0
while i < len(digit):
    sum += int(digit[i])
    i += 1
if sum == n:
    print("Neon Number")
else:
    print("Not neon number")
