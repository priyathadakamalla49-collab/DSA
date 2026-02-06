a = int(input("Enter amount: "))
t = a // 1000
print("1000's: ",t)
b = a - (t * 1000)
f = b // 500
print("500's",f)
r = b - (f*500)
print("remaining:",r)

amount = int(input("Enter amount: "))
a = amount // 1000
b = amount - (a*1000)
c = b // 500
d = b % 500
print("1000's: ",a)
print("500's: ",c)
print("Remaining: ",d)