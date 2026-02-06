name = input("Enter Word: ")
rev = ""
# for i in range(len(name)-1,-1,-1):
#     rev += name[i]
# print(rev)
i = len(name) - 1
while i >= 0:
    rev += name[i]
    i -= 1
print(rev)
if (name == rev):
    print("Palindrome")
else:
    print("Not Palindrome")