a = input("Enter Word:")
count = 0
vowels="aeiouAEIOU"
# for i in range(0,len(a)):
#     if a[i] not in vowels:
#         count += 1
i = 0
while i < len(a):
    if a[i] not in vowels:
        count += 1
    i+=1

print(count)
