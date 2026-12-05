
#wap to print all perfect numbers btw 1 and 500
"""
Example:

Input: 6

Factors: 1, 2, 3

Sum = 1 + 2 + 3 = 6
a perfect number excludes itself.
"""


# for num in range(1,501):
#     sum=0
#     for j in range(1,num):
#         if num%j==0:
#             sum+=j
#     if sum==num:
#         print(num)


#wap to  find the sum of digits at even postions and odd positions separetly in a given number

# num=int(input("enter a number: "))
# sum_even=0
# sum_odd=0
# pos=1

# num=str(num)

# for i in range(len(num)):
#     digit=int(num[i])
#     if pos%2==0:
#         sum_even+=digit
#     else:
#         sum_odd+=digit
#     pos+=1
# print("Sum of even positions:", sum_even)
# print("Sum of odd positions:", sum_odd)



#wap to check whether a given number is a palindrome without converting it into a string
# n=int(input("enter a number: "))
# # temp=n
# # rev=0
# # while n>0:
# #     digit=n%10
# #     rev=rev*10+digit
# #     n=n//10
# # if temp==rev:
# #     print("palindrome")
# # else:
# #     print("not")

#wap to print all armstrong numbers btw 1 and 1000

# for num in range(1,1001):
#     count=0
#     temp=num
#     while temp>0:
#         count+=1
#         temp=temp//10

#     temp=num
#     total=0
#     while temp>0:
#         digit=temp%10
#         total=total+(digit**count)
#         temp=temp//10
#     if total==num:
#         print(num)
        

#wap to check whether a number is strong number
# num=int(input("enter a number: "))
# temp=num
# sum=0
# while num>0:
#     digit=num%10
#     fact=1

#     for i in range(1,digit+1):
#         fact=fact*i
#     sum+=fact
#     num//=10
# if temp==sum:
#     print("strong number")
# else:
#     print("not")

#given two lists,wap to find the common elements using nested loops

# m=[1,2,3,4,5,6]
# n=[9,5,3,10,2]
# l=[]
# for i in m:
#     for j in n:
#         if i==j:
#             l+=[i]
# print(l)


#given a list of numbers and a target value ,wap to print all pairs whose sum is equal to the target

# l = [1, 2, 3, 4, 5]
# target = 5

# for i in range(len(l)):
#     for j in range(i+1, len(l)):
#         if l[i] + l[j] == target:
#             print(l[i], l[j]) #without duplicates


#wap to reverse each word in a sentence without changing the order of the words.
# s="good morning sai"
# word=s.split()
# rev=[]
# for i in word:
#     rev.append(i[::-1])
# print(" ".join(rev))





#wap to check whether two strings are anagrams using loops
'''Two strings are called anagrams if they contain the same characters with the same frequency, but the order of characters can be different.
Example 1: Anagrams
- String 1 = "listen"
- String 2 = "silent"'''


# s=input("enter a string:")
# k=input("enter a string:")
# if len(s)==len(k):
#     for i in s:
#         if s.count(i)!=k.count(i):
#             print("not anagrams")
#             break
#     else:
#         print("anagrams")
# else:
#     print("not anagrams")

# wap to count the frequency of each digit in a given number

num = int(input("Enter a number: "))
k = str(num)

seen = ""

for i in k:
    if i not in seen:
        print(i, "occurs", k.count(i), "times")
        seen += i



    


    
