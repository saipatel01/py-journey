#break statement


#wap to check the prime number

# n=int(input("enter a number:"))
# for i in range(2,n):
#     if n%2==0:
#         print("it is not a prime")
#         break
# else:
#     print("prime")

# import random
# a=random.randint(0,9)
# while True:
#     n=int(input("enter the number: "))
#     if n==a:
#         print("Congo")
#         break

'''
enter the number: 5
enter the number: 4
Congo
'''
#wap to check whether all the chars are in lowercase or not


# s="baalubali"
# for i in s:
#     if "A"<=i<="Z":
#         print("not lower case")
# else:
#     print("lower")
# #lower

#wap the value only if key are strings type

d={"a":"app","b":"boy","c":"cat"}
for i in d:
    if type(i)!=str:
        print("keyerror")
        break
    else:
        print(d[i])