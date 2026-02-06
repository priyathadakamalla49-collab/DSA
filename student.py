m = int(input("Enter MAths MArks:"))
p = int(input("Enter Physics Marks:"))
c = int(input("Enter Chemistry Marks:"))
# if m >= 35 and p >= 35 and c >= 35:
# if m >= 35 or p >= 35 or c>= 35:
if m >= 35 and p >= 35 or m>=35 and c >= 35 or p>= 35 and c>= 35:
    print("Pass")
else:
    print("Fail")