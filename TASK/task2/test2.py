#write a function to calculate bill(price ,quantity) that calculates and returns the totall bill amount.call the function and display the result

# def cal_bill(price,quantity):
#     total_bill=price*quantity
#     return total_bill
# print(cal_bill(100,7)) #700



#write a function find the largest (a,b,c) that accepts three numbers and returns the largest number

# def largest_num(a,b,c):
#     if a>b and a>c:
#         return a
#     elif b>a and b>c:
#         return b
#     else:
#         return c
# print(largest_num(5,2,6))


#write a function to calculate_grade(m1,m2,m3,m4,m5) that acccepts marks of subjects,calculates the average ,and return the grade based on the average

# def cal_grade(m1,m2,m3,m4,m5):
#     avg=(m1+m2+m3+m4+m5)/5
#     if avg>=90:
#        return "A"
#     elif avg>=80:
#         return "B"
#     elif avg>=70:
#         return "C"
#     elif avg>=50:
#         return "D"
#     elif avg<50:
#         return "F"
# print(cal_grade(90,80,50,60,70))#C


#write a function display_table(n) that accepts a number and displays its multiplication table from 1 to 10

# def table(n):
#     for i in range(1,11):
#         print(f"{n}X{i}={n*i}")
# table(5)
'''
5X1=5
5X2=10
5X3=15
5X4=20
5X5=25
5X6=30
5X7=35
5X8=40
5X9=45
5X10=50
'''

#waf to check_num(n) that accepts a number and displays whether the num is positive ,negative or zero

# def check_num(n):
#     if n>0:
#         print("positive num")
#     elif n<0:
#         print("negative num")
#     else:
#         print("zero")
# check_num(2)#positive num
# check_num(0)#zero
# check_num(-2)#negative num

#waf to display_factors(n) that accepts a num and display all its factors

# def factors(n):
#     for i in range(1,n+1):
#         if n%i==0:
#             print(i)
# factors(6)
'''
1
2
3
6
'''
#WAF to get_num() from the user  and returns the number,display the returned value

# def get_num():
#     n=int(input("enter a num: "))
#     return n
# print(get_num())

'''
enter a num: 139
139
'''

#WAF cal_sum() that accepts 5 numbers from the user,calculates their sum and returns the sum

# def cal_sum():
#     n1=int(input("enter a num: "))
#     n2=int(input("enter a num: "))
#     n3=int(input("enter a num: "))
#     n4=int(input("enter a num: "))
#     n5=int(input("enter a num: "))
#     total=n1+n2+n3+n4+n5
#     return total
# print(f"the sum is",cal_sum())
'''
enter a num: 1
enter a num: 2
enter a num: 3
enter a num: 4
enter a num: 5
the sum is 15
'''

#WAF get_even_num() that accepts 10 numbers from the user,stores the even nums and return them as list

# def get_even_num():
#     n1=int(input("enter a num1: "))
#     n2=int(input("enter a num2: "))
#     n3=int(input("enter a num3: "))
#     n4=int(input("enter a num4: "))
#     n5=int(input("enter a num5: "))
#     n6=int(input("enter a num6: "))
#     n7=int(input("enter a num7: "))
#     n8=int(input("enter a num8: "))
#     n9=int(input("enter a num9: "))
#     n10=int(input("enter a num10: "))
#     l=[n1,n2,n3,n4,n5,n6,n7,n8,n9,n10]
#     E=[]
#     for i in l:
#         if i%2==0:
#             E.append(i)
#     return E
# print(get_even_num())
        
"""
enter a num1: 1
enter a num2: 2
enter a num3: 3
enter a num4: 4
enter a num5: 5
enter a num6: 6
enter a num7: 7
enter a num8: 8
enter a num9: 9
enter a num10: 10
[2, 4, 6, 8, 10]
"""

#WAF to display _student() that accepts student name,roll num,marks from the user and display all the student details

# def student():
#     s=input("enter the name of student: ")
#     r=input("enter the roll num: ")
#     m=int(input("enter the marks: "))
#     print(f"student details\n name of the student is: {s}\n roll num is: {r}\n marks are: {m}")
# student()

"""
enter the marks: 985
student details
 name of the student is: sai
 roll num is: 23tq
 marks are 985
"""

#waf sum_of_dgits() that accepts a num from the user and display the sum of its digits

# def sum_of_digits():
#     n=int(input("enter a num: "))
#     total=0
#     for i in range(n+1):
#         digit=n%10
#         total+=digit
#         n=n//10
#     print(f" the sum of digits:",total)
# sum_of_digits()

'''enter a num: 12345
 the sum of digits: 15'''

