# Write a Python program to check if a number is positive.
# num=int(input("enter the number:"))
# if num>=0:
#     print("the number is positive")
# else:
#     print("the number is negative")

# Write a program to check whether a number is even or odd.
# num=int(input("enter the number:"))
# if (num%2==0):
#     print("the number is even")
# else:
#     print("the number is odd")

# Write a program to check whether a number is positive, negative, or zero.
# num=int(input("enter the number:"))
# if num>0:
#     print("the number is positive")
# elif num<0:
#     print("the number is negative")
# else:
#     print("the number is negative")

# Write a Python program to find the largest of two numbers using if.
# num_1=int(input("enter the number:"))
# num_2=int(input("enter the number:"))
# if (num_1>num_2):
#     print(num_1,"is larger")
# else:
#     print(num_2,"is larger")

# Write a program to check if a person is eligible to vote (age ≥ 18).
# age=int(input("enter your age:"))
# if age>=18:
#     print("the person is eligible to vote")
# else:
#     print("not eligible to vote")

# write a program to check whether the year is leap year or not
# year=int(input("enter the year:"))
# if (year%4==0 & year%100!=0) or (year%400==0):
#     print("the year is leap year")
# else:
#     print("the year is not a leap year")

# Write a program to check whether a character is a vowel or consonant.
# char=str(input("enter the character:"))
# if (char=="a") or (char=  ="e") or (char=="i") or (char=="o") or (char=="u"):
#     print("the character is vowel")
# else:
#     print("the character is constant")

# Write a program to classify temperature:
# temp=int(input("enter the teprature:"))
# if temp>30:
#     print("the temperature is hot")
# elif (20<=temp<=30):
#     print("the temperature is warm")
# else:
#     print("the temperature is cold")

# write a python function that accepts two integer numbers. if the product of the two numbers is less than or equal to 1000 , return their product , otherwise return their sum 
# def check():
#     num_1=int(input("enter the first  number:"))
#     num_2=int(input(" enter the second number:"))
#     product=num_1*num_2
#     sum=num_1+num_2
#     if (product<=100):
#         return product
#     else :
#         return sum
# print(check())     

# iterate through the first 10 numbewrs (0-9), in each iteration print the current number, previous number and their sum 
# def cumulative_sum():
#     print("printing previous number, current number and sum of previous and current number between the range of 0 to 10 ")
#     previous_num=0
#     for i in range(0,10):
#         sum=previous_num+i
#         print (f"current number = {i}, previous number = {previous_num}, sum of previous and current number = {sum}")
#         previous_num=i
# cumulative_sum()

# display only those characters which are present at even index number in given string 
# def string():
#     word=str(input(" enter the character:"))
#     for i in range(len(word)):
#         if i%2==0:
#             print(word[i])
# string()  

# def string():
#     word=str(input("enter the character:"))
#     char=(word[0::2])
#     for ch in char :
#         print(ch)
# string()  

# write a function to remove character from a string starting from index 0 upto n and return a new string 
# def remove_chars():
#     string=str(input("enter the string:"))
#     n=int(input("enter the number of character you want to remove from the string :"))
#     new_string=string[n+1:]
#     return new_string
# print(remove_chars())    

# write a program to swap the values of two variables,a and b , without using a third temporarily variable 
# def swap():
#     a=int(input("enter the value of a :"))
#     b=int(input("enter the value of b :"))
#     print(f"before swap:a={a},b={b}")
#     a,b=b,a
#     print(f"after swap:a={a},b={b}")
# swap()

# write a program that calculates a factorial a given number using a for loop 
# def calculate():
#     factorial=1
#     num=int(input("enter a number which you want calculate the factorial of :"))
#     for i in range(1,num+1):
#         factorial=factorial*i
#     return factorial    
# print(calculate())

# create a list of 5 fruits . add a new fruit to end of the list then remove the second fruit at (index 1)