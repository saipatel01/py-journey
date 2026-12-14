#sum of the proper factors
#ex=12
#sum:1+2+3+4+6=16

n=int(input("enter the number: "))
sum_factor=0
for i in range(1,n):
    if n%i==0:
        sum_factor+=i
print(f"The sum of proper factors of {n} :",sum_factor)

'''
enter the number: 12
The sum of proper factors of 12 : 16
'''