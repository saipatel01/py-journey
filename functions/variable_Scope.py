#global variable
# a=10
# def demo():
#     print("accessing the global variable inside the function:",a)
# print("accessing the global variable outside the function:",a)
# demo()
'''
accessing the global variable outside the function: 10
accessing the global variable inside the function: 10
'''

#modification global var outside the fun
# a=15
# def mod():
#     print("value of a is ",a)
# print(a)#15
# a%=2
# print(a)#1
# mod()#value of a is  1

#modification global var inside the fun
# a=10
# def add():
#     print(a)
#     a+=100
#     print(a)
# print(a)
# add() #UnboundLocalError: cannot access local variable 'a' where it is not associated with a value

#we need to use global keyword
# a=10
# def add():
#     global a
#     print(a)#10
#     a+=100
#     print(a)#110
# print(a)#10
# add()
# print(a)#110

#local variable

# def mul():
#     z=10
#     print("accessing the local variable inside the function",z)
# mul()#accessing the local variable inside the function 10
# print("accessing the local variable outside the function",z)                                                             ^
# #NameError: name 'z' is not defined

#modification
# def mul():
#     z=10
#     print("accessing the local variable inside the function before modification",z)
#     z*=3
#     print("accessing the local variable inside the function after modification",z)

# mul()
'''
accessing the local variable inside the function before modification 10
accessing the local variable inside the function after modification 30
'''

#nonlocal scope

# a=10
# def outer_fun():
#     b=20
#     def inner_fun():
#         print("acess non local:",b)#20
#     inner_fun()
#     print("access non local scope",b)
# #print(b)#NameError: name 'b' is not defined
# outer_fun()#access non local scope 20\


#modification

# a=10
# def outer_fun():
#     b=20
#     print("acess non local scope before :",b)
#     def inner_fun():
#         print("acess non local scope before modification:",b)
#         c=20
#         b+=c #UnboundLocalError: cannot access local variable 'b' where it is not associated with a value
#         print("acess non local scope before modification:",b)
#     inner_fun()
#     print("access non local scope after ",b)
# outer_fun()


#nonlocal keyword
a=10
def outer_fun():
    b=20
    print("acess non local scope before :",b)
    def inner_fun():
        nonlocal b
        print("acess non local scope before modification:",b)
        c=20
        b+=c 
        print("acess non local scope before modification:",b)
    inner_fun()
    print("access non local scope after ",b)
outer_fun()
'''
cess non local scope before : 20
acess non local scope before modification: 20
acess non local scope before modification: 40
access non local scope after  40
'''