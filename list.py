#Create a list of 5 fruits and print each fruit using a loop.
# def fruit():
#     fruits=["apple","mango","orange","litchi","banana"]
#     print(fruits)
#     for i in fruits:
#         print([i])
# fruit()

#Write a program to find the length of a list without using the len() function.
# list=["apple",2,"banana",6,"litchi"]
# print(list)
# count=0
# for item in list:
#     count+=1
# print("length of the list:",count)

#Take 5 numbers as input from the user and store them in a list.
# n=int(input("enter the values you wanna insert in the list:"))
# list=[]
# for i in range(n):
#     value=input(f"enter the value of list {i+1}: ")
#     list.append(value)
# print(list)

#Write a program to access the first, middle, and last element of a list.
# list=["apple","banana","kiwi","litchi","strawberry"]
# first=list[0]
# middle=list[len(list)//2]
# last=list[-1]
# print("first element:",first)
# print("middle element:",middle)
# print("last element:",last)

#Given a list [10, 20, 30, 40, 50], replace the third element with 100.
# list=[10,20,30,40,50]
# list.insert(2,100)
# print(list)

#Write a program to append, insert, and extend elements in a list.
# list=[10,20,30,40,50]
# list.append(4)
# list.insert(2,10)
# list.extend(["grapes","banana"])
# print(list)

#Remove all occurrences of a specific number (e.g., 3) from a list.
# list=[10,20,30,40,30,50]
# print(list)
# target=30
# while target in list:
#     list.remove(target)
# print("updated list:",list)

#Check if a given element exists in a list or not.
# list=[10,20,30,40,50]
# print(list)
# val=int(input("enter the value you want to search:"))
# if val in list:
#     print(val,"val exist in list")
# else:
#     print(val,"val doesn't exist in list")

#Reverse a list without using the reverse() method.
# list=[10,20,30,40,50]
# reversed_list=list[::-1]
# print("reversed list:",reversed_list)

#Write a program to find the sum and average of all elements in a numeric list.
# list=[10,20,30,40,50]
# count=sum(list)
# average=count/len(list)
# print("sum:",count)
# print("average:",average)

#Given a list of numbers, create a new list with only even numbers.
# list=list(map(int,input("enter the numbers you want to insert in the list:").split()))
# print(list)
# even=[]
# for num in list:
#     if num % 2==0:
#         even.append(num)
# print("even list :",even)

#Given a list of numbers, find the maximum and minimum without using max() or min().
# list=[10,20,30,40,50]
# max=list[0];min=list[0]
# for i in list:
#     if i>max:
#         max=i
#     if i<min:
#         min=i
# print("maximum number:",max)
# print("minimum number:",min)

#write a program to count how many times a specific element appears in the list
# num=[10,10,40,60,60]
# search=int(input("enter the number to count:"))
# count=0
# for item in num:
#     if item==search:
#         count+=1
# print(f"{search} appears {count} times in the list")

#write a program to merge two lists and remove duplicates
# numbers=[10,20,30]
# n=[20,60,10]
# total=numbers+n
# unique=[]
# for item in total:
#     if item not in unique:
#         unique.append(item)
# print("merged list without duplicates:",unique)

#write a program to print elements greater than the average value
# list=[10,20,30,40,50,60]
# print(list)
# average=sum(list)/len(list)
# print("average :",average)
# greater=[]
# for item in list:
#     if item>average:
#         greater.append(item)
# print("elements greater than the average",greater)

#write a program to swap first and last element of a list
# list=["apple","pineapple","litchi","strawberry"]
# print(list)
# first_element=list[0]
# last_element=list[-1]
# temp=first_element
# first_element=last_element
# last_element=temp
# list[0]=first_element
# list[-1]=last_element
# print("swapped list:",list)

#another method of doing this code directly using tuple unpacking
# list=["apple","pineapple","litchi","strawberry"]
# print(list)
# list[0],list[-1]=list[-1],list[0]
# print("swapped list:",list)

#write a program to sort a list of names alphabatically
# list=["seema","apple","vanika","preeti"]
# list.sort()
# print("sorted list:",list)

#write a program to create new list of squares of numbers
# num=[2,4,3,1,0]
# print(num)
# squares=[]
# for item in num:
#     squares.append(item**2)
# print("list of squares:",squares)

#write a program to remove empty strings from a list
# words = ["apple", "", "banana", "", "cherry", " "]
# cleaned = []

# for word in words:
#     if word.strip() != "":
#         cleaned.append(word)

# print("List after removing empty strings:", cleaned)

#write a program to create a list of 10 random numbers and sort them in ascending and descending order
# import random
# numbers=[random.randint(1,50) for i in range(7)]
# print("original list:",numbers)
# numbers.sort()
# print("ascending order:",numbers)
# numbers.sort(reverse=True)
# print("descending order:",numbers)

#Write a Python program to split a list into two halves.
# def split_list():
#     arr=[10 ,20,30,40,50,60]
#     n=len(arr)
#     if len(arr)%2!=0:
#         mid=(n+1)//2
#         list_1=arr[:mid]
#         list_2=arr[mid:]
#         print("list_1:",list_1)
#         print("list 2:",list_2)
    
#     else:
#         mid=n//2
#         list_1=arr[:mid]
#         list_2=arr[mid:]
#         print("list_1:",list_1)
#         print("list 2:",list_2)
    
# split_list()

#Write a program to find the second largest number in a list.
# arr=[10,20,30,40,100,90]
# arr.sort()
# second_large=arr[-2]
# print("second largest element of array is :",second_large)

#second method without using sort keyword
# arr=[10,20,30,70,50]
# sorted_arr=[]
# for  i in range(len(arr)):
#     min_val=min(arr)
#     sorted_arr.append(min_val)
#     arr.remove(min_val)
# print("sorted array:",sorted_arr)
# second_large_element=sorted_arr[-2]
# print("second largest element of the array is :",second_large_element)

#Given a list of words, create a list of words with length greater than 5.
# words = ["hello", "computer", "science", "py", "programming", "data"]
# word_list=[]
# for item in words:
#     if len(item)>5:
#         word_list.append(item)
# print("list of words with length 5:",word_list)

#write a python program to find the frequency of each element in the list
# numbers=[1,1,2,3,4,5,4,8]
# num_1=numbers[0]
# num_2=numbers[1]
# num_3=numbers[2]
# num_4=numbers[3]
# num_5=numbers[4]
# num_6=numbers[5]
# num_7=numbers[6]
# num_8=numbers[7]
# count=0
# for item in numbers:
#     if num_1==item:
#         count+=item
# print(count) doubt 

#separate positive and negative numbers into two lists
# numbers=[0,-1,3,-4,8,9,-10]
# negative_num=[]
# positive_num=[]
# zeroes=[]
# for item in numbers:
#     if item <0:
#         negative_num.append(item)
#     elif item==0:
#         zeroes.append(item)
#     else:
#         positive_num.append(item)
# print("original list:",numbers)
# print("negative number list:",negative_num)
# print("positive number list:",positive_num)
# print("zeroes:",zeroes)    

#write a program to remove duplicates without using set
# numbers=[1,1,2,3,4,5,4,8]
# for item in numbers:
#     if numbers.count(item)>1:
#         numbers.remove(item)
# print(numbers)

# write a program to find common elements between two list
# a=[1,2,3,5,4,8]
# b=[3,5,6,7]
# common=[]
# for item in a:
#     if item in b and item not in common:
#         common.append(item)
# print("list a :",a)
# print("list b :",b)
# print("common elements list:",common)

# write a program to calculate the frequency of each element in the list.
numbers=[1,1,2,3,4,5,4,8]
freq=[]
freq1=[]
for item in numbers:
    if numbers.count(item)>1:
        freq.append(item)
    else:
        freq1.append(item)