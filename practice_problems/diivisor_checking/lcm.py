
#LCM by using GCD
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
temp1=a
temp2=b
while b != 0:
    rem = a % b
    a = b
    b = rem
t=temp1*temp2
LCM=t//a
print("lcm is:", LCM)

'''
Enter first number: 12
Enter second number: 18
lcm is: 36
'''

#BRUTE FORCE METHO
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
large = max(a, b)
while True:
    if large % a == 0 and large % b == 0:
        print("LCM is:",large)
        break
    large += 1