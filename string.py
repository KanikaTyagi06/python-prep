# Print a string entered by the user.
# word=str(input("enter the string :"))
# print(word)

# Find the length of a string.
# word=str(input("enter the string :"))
# x=len(word)
# print(x)

# Print the first character of a string.
# word=str(input("enter the string :"))
# print(word[0])

# Print the last character of a string.
# word=str(input("enter the string :"))
# print(word[-1])

# Convert a string to uppercase.
# word=str(input("enter the string :"))
# x=word.upper()
# print(x)

# Convert a string to lowercase.
# word=str(input("enter the string :"))
# x=word.lower()
# print(x)

# Count the number of characters in a string.
# word=str(input("enter the string :"))
# count=0
# for ch in word:
#     count+=1
# print("number of character in word:",count)

# Check whether a given character exists in a string
# word=str(input("enter the string :"))
# ch=str(input("enter the character you wanna search in the list :"))
# found = False
# for i in word:
#     if(i==ch):
#         found=True
#         break
# if found:
#     print("character exist in the list:", ch)
# else:
#     print("element doesn't exist in the list")

# Count how many times a particular character appears in a string.
# word=str(input("enter the string :"))
# ch=str(input("enter the character whom you want to count the appearance :"))
# count=0
# for i in word:
#     if(i==ch):
#         count+=1
# print(count)

# Concatenate (join) two strings
# str_1=str(input("enter the string :"))
# str_2=str(input("enter the string :"))
# join=str_1+str_2
# print(join)

# Reverse a string.
# word=str(input("enter the string :"))
# reverse_str=""
# for i in range(len(word)-1,-1,-1):
#     reverse_str+=word[i]
# print(reverse_str)

# Print each character of a string on a new line.
# word=str(input("enter the string :"))
# for i in word:
#     print(i)


# Check whether a string is empty.
# word=str(input("enter the string :"))
# if word=="":
#     print("string is empty")
# else:
#     print("string in not empty")

# Replace one character with another in a string.
# word=str(input("enter the string :"))
# ch=str(input("enter the character you wanna replace:"))
# replace_ch=str(input("enter the character you wanna print:"))
# new_word=""
# print("original string:",word)
# for i in word:
#     if i==ch:
#         new_word+=replace_ch
#     else:
#         new_word+=i
# print(new_word)

# Remove all spaces from a string.
# word=str(input("enter the string :"))
# new_word=""
# for i in word:
#     if i!=" ":
#         new_word+=i
# print(word)
# print(new_word)
            
if __name__ == '__main__':
    n = int(input())
    arr = map(int, input().split())
    for i in range(len(arr)):
        for j in range(len(arr)+1,n):
            if arr[i]>arr[j]:
                arr[i],arr[j]=arr[j],arr[i]
                print(arr[-2])
            
        





    
    










