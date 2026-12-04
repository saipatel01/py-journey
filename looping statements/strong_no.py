#wap to check whether the given number is strong number or not
"""
Example:

Input: 145
- 1! = 1
- 4! = 4 × 3 × 2 × 1 = 24
- 5! = 5 × 4 × 3 × 2 × 1 = 120
Sum = 1 + 24 + 120 = 145
"""


n = int(input("enter no: "))
temp = n
total = 0

while n > 0:
    rem = n % 10
    fact = 1

    for i in range(1, rem + 1):
        fact = fact * i

    total = total + fact
    n = n // 10

if total == temp:
    print("strong number")
else:
    print("not a strong number")
