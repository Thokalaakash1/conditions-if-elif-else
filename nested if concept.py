#conditions
#if condition by using comparison operators
#<,>,<=,>=,!=,==
'''a=4
b=8
if a<n:
    print("true")'''

'''a=4
b=8
if a>b:
    print("true")'''

'''a=5
b=9
if a<=b:
    print("true")'''


'''a=6
b=10
if a>=b:
    print("true")'''


'''a=4
b=8
if a!=b:
    print("not equal")'''

'''a=8
b=8
if a==b:
    print("true")'''



'''a=int(input("a value"))
b=int(input("b value"))
if a<b:
    print("less")'''


'''a=int(input("a value"))
if a>7:
    print("greater")'''

'''a="python"
if a!="java":
    print("equal")'''


'''a="pyhton"
if a=="python":
    print("equal")'''


'''a=input("data")
if a=="python":
    print("equal")'''

#if conditions by using logical operators
#and or not
'''a=7
b=9
if a<b and b>a:
    print("true")'''
'''a=7
b=9
if a<=b and b>=a:
    print("true")'''
'''a=5
b=10
if a!=b and b==a:
    print("true")'''
'''a=9
b=12
if a<b or b>a:
    print("true")'''
'''a=11
b=13
if a<=b or b>=a:
    print("true")'''
'''a=9
b=12
if a<b or b>a:
    print("true")'''
'''a=4
b=8
if not a>b:
    print("less")'''
'''a=4
b=8
if not a<b and b>a:
    print("less")'''
'''a=int(input("a value"))
b=int(input("b value"))
if a<b and b>a:
    print("less")'''
'''a=input("data")
if a=="pooja" or a=="priya":
    print("true")'''

#identity
'''a=6
if type(a) is int:
    print("it is int")'''


'''a=5.6
if type(a) is float:
    print("true")'''

'''a=6
if type(a) is not int:
    print("it is int")'''


'''a=1+2j
if type(a) is complex:
    print("it is complex")'''


'''a=int(input())
if type(a) is int:
    print("true")'''
#membership operators
#in,not in
'''a=[10,20,30,40,50,60]
if 60 in a:
    print("true")'''


'''a=[10,20,30,40,50,60]
if 60 not in a:
    print("true")'''


'''a=[10,20,30,40,50,60]
if 70 not in a:
    print("true")'''

'''a=int(input("enter a value"))
if 40 in a:
    print("true")#error'''


'''a=int(input())
b=[2,3,4,5,6,7,8]
if b in a:
    print("true")'''


#if-else conditions by using comparison operators
'''a=3
b=6
if a<b:
    print("less")
else:
    print("true")'''

'''a=3
b=6
if a>b:
    print("less")
else:
    print("true")'''


'''a=6
b=7
if a<b:
    print("true")
else:
    print("false")'''


'''a=6
b=7
if a==6 or a>b:
    print("true")
else:
    print("false")'''


'''a=6
b=7
if type(a) is not int:
    print("true")
else:
    print("false")'''
'''#identity
a=3
if type(a) is int:
    print("true")
else:
    print("false")'''
#if-elif-else
'''a=4
b=8
if a<b:
    print("less")
elif b>a:
    print("greater")
else:
    print("true")'''

'''a=4
b=8
if a==b:
    print("less")
elif b>a:
    print("greater")
else:
    print("true")'''

'''a=4
b=8
if a==b:
    print("less")
elif b<a:
    print("greater")
else:
    print("true")'''

#logical operators
'''a=4
b=8
if a<b:
    print("less")
elif b>a:
    print("greater")
elif a==b:
    print("equal")
else:
    print("true")'''

#using logical operators
'''a=4
b=8
if a<b and b>a:
    print("a greater")
else:
    if b>c:
        print("b greater")
    else:
        print("c greater")'''

'''a="ravi"
if a=="ravi" or a=="suresh":
    print("true")
else:
    print("false")'''

'''a=4
if type(a) is not int:
    print("not int")
elif type(a) is not float:
    print("it is not a float")
else:
    print(type(a))'''


'''a="akash"
if a in a:
    print("true")
elif k not in a:
    print("false")
else:
    print("it contain all characters")'''

#multiple-if
'''a=8
b=10
if a<b:
    print("less")
if b>a:
    print("greater")
if a!=b:
    print("not equal")'''

'''a=8
b=10
if a==b:
    print("less")
if b>a:
    print("greater")
if a!=b:
    print("not equal")'''

#using logical
'''a=7
b=9
if a<b and b>a:
    print("true")
if(a!=b):
    print("false")'''

'''a=6
b=7
if a<b or b>a:
    print("true")
if a>b or b>a:
    print("true")
if a!=b:
    print("not equal")'''

'''a="akash"
if "a" not in a:
    print("false")
if "a" in a:
    print("true")'''

#using identity
'''a=[1,2,3,4,5]
if type(a) is list:
    print("true")
if len(a)==5:
    print("true")'''

'''a="akash"
if "a" not in a:
    print("false")
if "a" in a:
    print("true")'''

#nested-if
'''a=5
b=10
if a<b:
    print("less")
    if b>a:
        print("greater")'''


'''a=5
b=10
if a==b:
    print("less")
    if b>a:
        print("greater")'''

'''a=6
b=7
if a<b:
    print("a is less")
    if b>a:
        print("b is greater")
    if a!=b:
        print("not equal")
    else:
        print("equal")'''
'''a=5
b=10
if a<b:
    print("less")
    if b==a:
        print("greater")
    else:
        print("less")'''

'''a=9
b=11
if a>b:
    print("less")

    if b>a:
        print("greater")
else:
    print("true")'''

'''a=5
b=10
if a>b:
    print("less")
    if a<b:
        print("true")
    else:
        print("false")
else:
    print("b is a greater")'''


'''#voting
age=int(input())
if age>=18:
    print("They are eligible for voting")
else:
    print("They are not elgible for voting")

#even or odd
number=int(input())
if number>0:
    if number%2==0:
        print("it is even")
    else:
        print("it is odd")

#leap year
year=int(input())
if year%4==0:
    print("leap year")
else:
    print("not a leap year")
    
a=input()
b=["akash","ravi","suresh"]
if a in b:
   print(f"welcome {a}")
else:
    print(f"welcome guest")'''
#vowels
a=input().lower()
b=['a','e','i','o','u']
for i in a:
    if i in b:
        print("vowels")
    else:
        print("consonents")

        
        
    

