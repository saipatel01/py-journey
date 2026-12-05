

# for i in range(1,5):
#     for j in range(1,3):
#         print(i,j)

# l=["hello","python"]
# for i in l:
#     for j in i:
#         print(i,j)

"""
wap to create a dictionary where by taking all elements from the list finding the length without length method"""

# l=["panipuri","mirchibajji","pavbhaji","samosa","eggmaggie"]
# d={}
# for i in l:
#     length=0
#     for j in i:
#         length+=1
#     d[i]=length
# print(d)
"""
{'panipuri': 8, 'mirchibajji': 11, 'pavbhaji': 8, 'samosa': 6, 'eggmaggie': 9}
"""

'''
wap to create a dictionary where by taking all elements from the list finding the no of vowels in the respective string

'''
l=["saikumar pasunuti","shiva joruka","belly gollapalli"]
d={}
for i in l:
    count=0
    for j in i:
        if j in "AEIOUaeiou":
            count+=1
        d[i]=count
print(d)
'''
{'saikumar pasunuti': 8, 'shiva joruka': 5, 'belly gollapalli': 5}
'''


#wap to print all the prime numbers within the range of 1,100
l=[]
for num in range(1,101):
    if num>1:
        for i in range(2,num):
            if num%i==0:
                break
        else:
            l.append(num)
print(l)

'''[1, 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]'''

#wap to extract all the palindrome from given list

l=["naman","Sai","madam","malayalam","wow","telugu","mom","hindi"]
d=[]
for word in l:
    res=""
    for char in word:
        res=char+res
    if word==res:
        d.append(word)
print(d)
"""
['naman', 'madam', 'malayalam', 'wow', 'mom']
"""


