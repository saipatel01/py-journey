#happy number

'''
A Happy Number is a number in which we repeatedly replace the number with the sum of the squares of its digits until we get 1.

2. Example 1: Happy Number
Input: 19

Step 1: Separate the digits.
Digits = 1 and 9
Square each digit and add:
1^2 + 9^2 = 1 + 81 = 82
Step 2: Repeat with 82.
8^2 + 2^2 = 64 + 4 = 68
Step 3: Repeat with 68
6^2 + 8^2 = 36 + 64 = 100
Step 4: Repeat with 100.
1^2 + 0^2 + 0^2 = 1
'''

n=int(input("enter a number: "))
seen = set()
while n != 1 and n not in seen:
    seen.add(n)
    total = 0
    while n>0:
        digit=n%10
        square=digit**2
        total+=square
        n=n//10
    n=total
if n==1:
    print("Happy Number")
else:
    print("Not a Happy Number")

