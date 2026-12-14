'''
Two numbers are called Co-prime numbers if their GCD (HCF) is exactly 1.
In simple words, two numbers should not have any common factor other than 1.

'''
a=int(input("enter a number: "))
b=int(input("enter a number: "))

while b != 0:
    rem = a % b
    a = b
    b = rem
if a==1:
    print("co prime numbers")
else:
    print("Non co-prime numbers")

'''
enter a number: 14
enter a number: 25
co prime numbers
'''
a = int(input("Enter a number: "))
b = int(input("Enter a number: "))

small = min(a, b)
count = 0

for i in range(1, small + 1):
    if a % i == 0 and b % i == 0:
        count += 1

if count == 1:
    print("Co-prime numbers")
else:
    print("Non co-prime numbers")

'''
Enter a number: 3
Enter a number: 5
Co-prime numbers
'''
