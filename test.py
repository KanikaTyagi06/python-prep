#program which calculate the perimeter and area of a rectangle
# def per():
#     l = 5
#     b = 9
#     area = l * b
#     print(area)
#     perimeter = 2 * (l + b)
#     print(perimeter)

# per()
# def cube():
#     num=int(input("enter the number:"))
#     cube=num*num*num
#     print(cube)
# cube()

#program which calculate compound interest
# def compound_interest():
#     p=int(input("enter the principle amount:"))
#     r=int(input("enter the rate of interest per year:"))
#     n=int(input("enter the number of periods(years):"))
#     A = p * (1 + r/100) ** n
#     CI = A - p
#     print("annual amount is",A)
#     print("compound interest is",CI)
# compound_interest()
# a=25
# b=5
# if (a)==(b*b):
#     print(a,"and",b, "value are same")
# else:
#     print(a,"and",b,"are not equal")

#program which show which number is grater among all three numbers
# a=5
# b=9
# c=7
# if (a>b):
#     print(a," is greater")
# elif(a>c):
#     print(a," is greater")
# elif(b>a):
#     print(b," is greater")   
# elif(b>c):
#     print(b," is greater")
# elif(c>a):
#     print(c," is greater")
# else:
#     print(c," is greater")

#program that calculates the area of circle
# def circle():
#     pi=3.14159
#     r=float(input("enter the value of radius:"))
#     area=pi*r**2
#     print("area of circle is:",area)
# circle()

#write a program to swap two numbers without using a third variable
def swap():
    a=int(input("enter the value:"))
    b=int(input("enter the value :"))
    print("before swapping:a=",a,", b=",b)
    a=a+b
    b=a-b
    a=a-b
    print("after swapping a=",a,",b=",b)
swap()

#write a program that inputs three numbers and calculates their average
# def avg():
#     x=int(input("enter the value:"))
#     y=int(input("enter the value:"))
#     z=int(input("enter the value:"))
#     avg=x*y*z//3
#     print("the average of three numbers is:",avg)
# avg()