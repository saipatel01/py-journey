'''An Automorphic Number is a number whose square ends with the same digits as the original number.

Examples:
- 5 → (5^2 = 25) → Ends with 5. So, Automorphic.
- 6 → (6^2 = 36) → Ends with 6. So, Automorphic.
- 25 → (25^2 = 625) → Ends with 25. So, Automorphic.
- 76 → (76^2 = 5776) → Ends with 76. So, Automorphic.
- 7 → (7^2 = 49) → Does not end with 7. Not Automorphic.'''


num = int(input("Enter a number: "))
square = num * num
temp = num
count = 0

while temp > 0:
    count += 1
    temp //= 10
if square % (10 ** count) == num:
    print("Automorphic Number")
else:
    print("Not an Automorphic Number")
