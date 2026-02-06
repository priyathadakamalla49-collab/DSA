m = int(input("Enter Number: "))
n = int(input("Enter Number: "))
while m <= n:
    i = 1
    count = 0
    while i <= m:
        if m % i == 0:
            count+=1
        i += 1
    if count == 2:
        print(m)
    m += 1

