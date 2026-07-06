# write a program to check whether the number is positive,negative or zero
# num=int(input("enter the number:"))
# if num<0:
#     print("the number is negative:",num)
# elif num>0:
#     print("the number is positive :",num)
# else:
#     print("the number is zero:",num)

#write a program to check if a number is even or odd using comparision operators
# num=int(input("enter the number:"))
# if (num%2==0):
#     print("the number is even:",num)
# else:
#     print("the number is odd:",num)
        
# write a program that takes marks of a student and prints whether they passed (>=40)or failed.
# marks=float(input("enter the marks:"))
# if (marks>=40):
#     print("you are passed")
# else:
#     print("you are failed")

#write python program to check whether two strings are equal or not 
# str1=str(input("enter the first string:"))
# str2=str(input("enter the first string:"))
# if (str1==str2):
#     print("strings are equal")
# else:
#     print("strings are not equal")

#some intermediate interview level questions
# Triangle Validity
# a=float(input("enter the value of first side of triangle:"))
# b=float(input("enter the value of second side of triangle:"))
# c=float(input("enter the value of third side of triangle:"))
# if (a+b)>c or (b+c)>a or (c+a)>b:
#     print("the triangle is a valid triangle")
# else:
#     print("the triangle is not a valid triangle")

# Check Character Type
# char=str(input("enter the character:"))
# if char.isalpha():
#     print("the character is a alphabet")
# elif char.isdigit():
#     print("the character is a digit")
# else:
#     print("the character is a special character")

# Salary Bonus
# A company gives bonus based on years of service.
# year_of_service=int(input("enter the number of years for which a employee has worked for in this company:"))
# if year_of_service>10:
#     print("earned bonus 10%")
# elif 6<=year_of_service<=10:
#     print("earned bonus 8%")
# elif 3<=year_of_service<=5:
#     print("earned bonus 5%")
# else:
#     print("no bonus")

# Electricity Bill Calculation
# Write a program to calculate the total bill.
electricity_bill=float(input("enter the amount of electrity bill:"))
if electricity_bill<=100:
    print("the unit for electricity bill is of 5rs")