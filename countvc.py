a = input("Enter Word: ")
vcount = 0
ccount = 0
vowels="aeiouAEIOU"
# for i in range(0,len(a)):
#     if  a[i] in vowels:
#         vcount += 1
#     else:
#         ccount += 1
i = 0
while i < len(a):
    if a[i] in vowels:
        vcount += 1
    else:
        ccount += 1
    i += 1
print("Vowels=",vcount,"Constants=",ccount)