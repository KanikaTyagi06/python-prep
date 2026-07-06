#write a python program to check if a character exists in a given string
# string=str(input("enter the string:"))
# ch=str(input("enter the character you want to search:"))
# if (ch in string):
#     print(ch," is present in string")
# else:
#       print(ch,"is not present in string")

#write a python program to check whether an element exists in a list. method1
# list=["anand","vanika","sneha"]
# if("anand" in list ):
#     print("element is present in the list")
# else:
#     print("element is not present in the list")

# method 2.take input by a user in one line
# def fun():
#     numbers=list(map(int,input("enter the numbers: ").split()))
#     print("list:",numbers)
#     num=int(input("enter the number you wanna search in the list:"))
#     if (num in numbers):
#         print("element is present in the list")
#     else:
#         print("element is not present in the list")
# fun()

#method 3 take string input from the user
# words = list(map(str, input("Enter the words: ").split()))
# print("List 1:", words)

# string = input("Enter the string: ").split()
# print("List 2:", string)

# search = input("Enter the string you want to search: ")

# if search in words:
#     if search in string:
#         print("The string is present ")
#     else:
#         print("The string is NOT present in the second string ")
# else:
#     print("The string is NOT present in the first list ")

#method 4 take list of integers using a loop
# n=int(input("enter the numbers:"))
# nums=[]
# for i in range(n):
#     val=int(input(f"enter number {i+1}:"))
#     nums.append(val)
# print('your list of numbers',nums)
# number=int(input("enter the number you wanna search"))
# if(number in nums):
#     print("value is present")
# else:
#     print("value is not present")

#write a program that searches for a number in a tuple string using in 
# string = tuple(input("Enter the string: ").split())
# print("tup 2:", string)
# search=str(input("enter the string:"))
# if (search in string):
#     print(" number is present in a string")
# else:
#     print("number is not present in a string")
