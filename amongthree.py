n1 = int(input("Enter Num 1:"))
n2 = int(input("Enter Num 2:"))
n3 = int(input("Enter Num 3:"))
if n1 > n2 and n1 > n3:
    print(n1," is greater number ")
elif n2>n1 and n2 > n3:
    print(n2,"is greater number")
else:
    print(n3,"is greater number")

if n1 < n2 and n1 < n3:
    print(n1,"is smaller number")
elif n2 < n1 and n2 < n3:
    print(n2,"is smaller number")
else:
    print(n3, " is smaller number")