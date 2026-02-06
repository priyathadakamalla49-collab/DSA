ts = int(input("Enter Total Seconds:"))
hr = ts // 3600
m = (ts % 3600) //60
s = ts % 60
print("Hours:",hr,"Minutes:",m,"Seconds:",s)

