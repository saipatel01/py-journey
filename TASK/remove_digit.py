#remove a particular digit from a number
'''
input=12345
digit to remove=3
output=1245

'''
num=int(input("enter a number: "))
remove=int(input("enter a number: 3"))
place=1
res=0
while num>0:
    digit=num%10
    if digit!=remove:
        res=digit*place+res
        place*=10
    num=num//10
print("result",res)

     
    

