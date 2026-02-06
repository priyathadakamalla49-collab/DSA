a = input("Enter word: ")
vowel = "aeiouAEIOU"
count = 0
# for i in range(0,len(a)):
#     if a[i] in vowel:
#         count += 1
i = 0
while i < len(a):
    if a[i] in vowel:
        count += 1
    i+=1
print(count)
        