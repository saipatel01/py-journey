#WAF to check whether the number is armstrong or not
def armstrong(n):
    count=0
    temp=n
    while temp>0:
        count+=1
        temp//=10
    total=0
    temp=n
    while n>0:
        digit=n%10
        total=total+(digit**count)
        n=n//10
    if total==temp:
        print(f"The num {temp} is armstrong ")
    else:
        print(f"The num {temp} is not an armstrong ")
armstrong(153)
armstrong(139)
'''
enter a number: 153
armstrong 
'''

#WAF to print all prime numbers given within a range
# def prime():
#     l=[]
#     for num in range(1,101):
#         for i in range(2,num):
#             if  num%i==0:
#                 break
#         else:
#             l.append(num)
#     print(l)
# prime()
'''
[1, 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
'''


#WAF to check whether the string is palindrome or not
def palindrome(s):
    rev=""
    for i in s:
        rev=i+rev
    if rev==s:
        print(f"The string {s} is a palindrome")
    else:
        print(f"The string {s} is not a palindrome")
palindrome("madam")
palindrome("sai")

'''The string madam is a palindrome
The string sai is not a palindrome'''