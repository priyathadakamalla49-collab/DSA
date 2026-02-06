n = int(input("Enter num: "))
d = str(n)
rev = ""
# for i in range(len(d)-1,-1,-1):
#     rev += d[i]
i = len(d) - 1
while i >= 0:
    rev += d[i]
    i -= 1
print(rev)

if rev == d:
    print("palindrome num")
else:
    print("not palindrome")
