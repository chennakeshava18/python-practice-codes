#1 check whether the number is positive or negative
# num=int(input("enter a number:"))
# if num > 0:
#     print("positive")
# elif num<0:
#     print("negative")
# else:
#     print("zero")
#2 check whether the number is even or odd
# num=int(input("enter a number:"))
# if num % 2==0:
#     print("even")
# else:
#     print("odd")
#3 sum of first N natural numbers
# num=int(input("enter a number:"))
# sum=0
# for i in range(1,num+1):
#     sum=sum+i
# print("sum of first N natural numbers is:",sum)
#4 sum of numbers in a given range
# num1=int(input("enter a first number:"))
# num2=int(input("enter a second number:"))
# sum=0
# for i in range(num1,num2+1):
#     sum=sum+i
# print("sum of numbers in a given range is:",sum)
#5 greatest of two numbers
# num1=int(input("enter a first number:"))
# num2=int(input("enter a second number:"))
# if num1>num2:
#     print("the first one is greater than second one")
# else:
#     print("the second one is greater than first one")
#6 greatest of three number
# num1=int(input("enter a first number:"))
# num2=int(input("enter a second number:"))
# num3=int(input("enter a third number:"))
# if num1>num2 and num1>num3:
#     print("num1 is greater")
# elif num2>num1 and num2>num3:
#     print("num2 is greater")
# else:
#     print("num3 is greater")
#7 Leap year or not
# year=int(input("enter a year:"))
# if (year % 400 ==0)  or (year % 4==0 and year % 100!=0):
#     print("it is a leap year:")
# else:
#     print("it is not a leap year:")
#8 check whether the number is prime or not
# num=int(input("enter a number:"))
# if num<=1:
#     print("it is not a prime number")
# else:
#     for i in range(2,num):
#         if num % i==0:
#             print("it is not a prime number")
#             break
#     else:
#         print("it is  a prime number")
#9 sum of digits of a number
# num=int(input("enter a number:"))
# sum=0
# while num>0:
#     digit=num%10
#     sum=sum+digit
#     num=num//10
# print("sum of digits in a number is:",sum)
#10 reverse a number
# num=int(input("enter a number:"))
# rev=0
# while num>0:
#     digit=num%10
#     rev=rev*10+digit
#     num=num//10
# print("reversed number is:",rev)
#11 Palindrome number
# num=int(input("enter a number:"))
# original=num
# rev=0
# while num>0:
#     digit=num%10
#     rev=rev*10+digit
#     num=num//10
# if original==rev:
#     print("the number is palindrome")
# else:
#     print("the number is not palindrome")
#12 Armstrong number
# num=int(input("enter a number:"))
# temp=num
# sum=0
# power=len(str(num))
# while temp>0:
#     digit=temp%10
#     sum=sum+digit**power
#     temp=temp//10
# if sum==num:
#     print("it is an armstrong number")
# else:
#     print("it is not an armstrong number")
#13 prime number with in a given range
# start=int(input("enter a starting number:"))
# end=int(input("enter a ending number:"))
# for num in range(start,end+1):
#     if num>1:
#         for i in range(2,num):
#             if num%i==0:
#                 break
#         else:
#             print(num,end=" ")
#14 Armstrong number within a given range
# start=int(input("enter a starting number:"))
# end=int(input("enter a ending number:"))
# for num in range(start,end+1):
#     temp=num
#     power=len(str(num))
#     sum=0
#     while temp>0:
#         digit=temp%10
#         sum=sum+digit**power
#         temp=temp//10
#     if sum==num:
#         print(num,end=" ")
# 15 fibonacci series up to nth terms
# n=int(input("enter a number of terms:"))
# a,b=0,1
# for i in range(n):
#     print(a,end=" ")
#     c=a+b
#     a=b
#     b=c
#16 factorial of a number
# n=int(input("enter a number:"))
# fact=1
# for i in range(1,n+1):
#     fact=fact*i
# print("factorial of a number is:",fact)
# factorial of a number using recursion
# def factorial(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return n*factorial(n-1)
# n=int(input("enter a number:"))
# print(factorial(n))
#17 find the nth tem of the fibonacci series
# n=int(input("enter the position:"))
# a,b=0,1
# if n==1:
#     print(a)
# elif n==2:
#     print(b)
# else:
#     for i in range(3,n+1):
#         c=a+b
#         a=b
#         b=c
#     print(b)
#18 power of a number
# a=int(input("enter a base number:"))
# b=int(input("enter power number:"))
# result=a**b
# print(result)
#19 factors of a number
# n=int(input("enter a number:"))
# for i in range(1,n+1):
#     if n%i==0:
#         print(i,end=" ")
#20 finding prime factors of a number
# n=int(input("enter a number:"))
# for i in range(2,n+1):
#     if n % i==0:
#         count=0
#         for j in range(1,i+1):
#             if i % j==0:
#                 count=count+1
#         if count==2:
#             print(i,end=" ")
#21 check whether the number is Strong number or not
# n=int(input("enter a number:"))
# temp=n
# sum=0
# while temp>0:
#     digit=temp % 10
#     fact=1
#     for i in range(1,digit+1):
#         fact=fact*i
#     sum=sum+fact
#     temp=temp//10
# if sum==n:
#     print("it is a strong number:")
# else:
#     print("it is not a strong number")
#22 checking whether the number is  perfect number or not
# n=int(input("enter a number:"))
# sum=0
# for i in range(1,n):
#     if n%i==0:
#         sum=sum+i
# if sum==n:
#     print("it is a perfect number:")
# else:
#     print("it is not a perfect number")
#23 check whether the number is perfect square or not
# n=int(input("enter a number:"))
# for i in range(1,n+1):
#     if i*i==n:
#         print("it is a perfect square")
#         break
# else:
#     print("it is not a perfect square")
#24 check whether the number is automorphic number or not
# n=int(input("enter a number:"))
# square=n*n
# if str(square).endswith(str(n)):
#     print("the number is automorphic number")
# else:
#     print("the number is not automorphic number")
#25 check whether the number is harshad number or not
# n=int(input("enter a number:"))
# temp=n
# sum=0
# while temp>0:
#     digit=temp%10
#     sum=sum+digit
#     temp=temp//10
# if n%sum==0:
#     print("the number is harshad number")
# else:
#     print("the number is not harshad number")
#26 check whether the number is abundant number or not
# n=int(input("enter a number:"))
# sum=0
# for i in range(1,n):
#     if n%i==0:
#         sum=sum+i
# if sum>n:
#     print("it is a abundant number")
# else:
#     print("it is not a abundant number")
#27 check whether the two numbers are friendly pair or not
# a=int(input("enter a number:"))
# b=int(input("enter another number:"))
# sum1=0
# sum2=0
# for i in range(1,a):
#     if a % i==0:
#         sum1=sum1+i
# for i in range(1,b):
#     if b % i==0:
#         sum2=sum2+i
# if sum1==b and sum2==a:
#     print("friendly pair")
# else:
#     print("not friendly pair")
#28 Least common Multiple(LCM)
# a=int(input("enter a number:"))
# b=int(input("enter another number:"))
# num = max(a, b)
# while True:
#     if num % a==0 and num % b==0:
#         print("Lcm",num)
#         break
#     num=num+1
#29 Highest common factor(HCF)
# a=int(input("enter a number:"))
# b=int(input("enter another number:"))
# while b!=0:
#     a,b=b,a%b
# print("GCD",a)
#30 binary to decimal conversion
# binary=int(input("enter a number:"))
# decimal=0
# power=1
# while binary>0:
#     digit=binary%10
#     decimal=decimal+digit*power
#     power=power*2
#     binary=binary//10
# print("Decimal is:",decimal)




 














