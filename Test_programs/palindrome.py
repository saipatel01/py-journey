'''wap to  check whether a given number is a palindrome
ex:
input=121
output:palindrome number

explanation:The reverse of 121 is also 121'''


# num = int(input("Enter a number: "))
# original=num
# rev=0

# while num>0:
#     digit =num % 10
#     rev = rev * 10 + digit
#     num = num//10

# if original == rev:
#     print("Palindrome number")
# else:
#     print("Not a palindrome number")



'''
perfect number
wap to check whether a given number is perfect number
ex:
input:6
output:perfect number
explanation:1+2+3=6
the sum of all factors
'''
# n=int(input("enter no: "))
# total=0
# for i in range(1,n):
#     if n % i ==0:
#         total+=i
# if total==n:
#     print("perfect no")
# else:
#     print("not a perfect no")

"""
all digits are odd
"""
# n = input("Enter a number: ")

# for i in n:
#     if int(i) % 2 == 0:
#         print("Not all digits are odd")
#         break
# else:
#     print("All digits are odd")


'''
product of first and last digits
'''
# n = int(input("Enter a number: "))
# prod = 1

# last = n % 10

# while n > 0:
#     res = n % 10
#     first = res
#     n = n // 10

# prod = first * last

# print(prod)





'''
5.strong number
input=145

explanation=1!+4!+5!=1+24+120=145

'''

# n = int(input("enter no: "))
# temp = n
# total = 0

# while n > 0:
#     rem = n % 10
#     fact = 1

#     for i in range(1,rem + 1):
#         fact = fact * i

#     total = total + fact
#     n = n // 10

# if total == temp:
#     print("strong number")
# else:
#     print("not a strong number")

'''
6.Harshad number

input=18

explanation:
sum of digits=1+8=9
18 is divisible by 9
'''
# num=int(input("enter a number: "))
# sum=0
#temp=num
# while num>0:
#     digit=num%10
#     sum+=digit
#     num=num//10

# if temp%sum==0:
#     print("harshad number")




'''
7.neon number
input=9
9**2=81
sum of digits=8+1=9
'''
# num=int(input("enter a number: "))
# sum=0
# square=num**2
# while square>0:
#     digit=square%10
#     sum+=digit
#     square=square//10
# if num==sum:
#     print("neon")
# else:
#     print("not")





'''
spy number

input=123
sum=1+2+3=6
prod=1*2*3=6
sum=prod
'''
# num=int(input("enter a number: "))
# temp=num
# sum=0
# prod=1
# while num>0:
#     digit=num%10
#     sum+=digit
#     num=num//10
   
# while temp>0:
#     rem = temp % 10
#     prod = prod * rem
#     temp = temp // 10

# if sum==prod:
#     print("spy number")
# else:
#     print("not spy number")

'''
9.Duck Number
input=1023

the given number contains the digit 0(excluding leading zeros)
Important: Zero should not be present at the beginning of the number.
'''

# num = int(input("Enter a number: "))

# while num > 0:
#     digit = num % 10

#     if digit == 0:
#         print("Duck Number")
#         break

#     num = num // 10

# else:
#     print("Not a Duck Number")





'''
10.Disarium Number
input=135
explanation:
1^1+3^2+5^3=1+9+125=135
'''
# num = int(input("Enter a number: "))
# temp = num
# sum = 0
# count = len(str(num))

# while num > 0:
#     digit = num % 10
#     sum += digit ** count
#     count -= 1
#     num = num // 10

# if temp == sum:
#     print("Disarium Number")
# else:
#     print("Not a Disarium Number")

