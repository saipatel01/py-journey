#brute force
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
while b != 0:
    rem = a % b
    a = b
    b = rem

print("GCD is:", a)
'''
Enter first number: 48
Enter second number: 18
GCD is: 6
'''


#euclid 
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
small = min(a, b)

for i in range(small, 0, -1):
    if a % i == 0 and b % i == 0:
        print("GCD is:", i)
        break
'''
Enter first number: 48
Enter second number: 18
GCD is: 6
'''
