Python 3.13.9 | packaged by Anaconda, Inc. | (main, Oct 21 2025, 19:09:58) [MSC v.1929 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#OPERATORS
#ARTHEMATIC OPERATORS
a=20
b=30
a+b
50
a-b
-10
a*b
600
a/b
0.6666666666666666
a//b
0
a%b
20
a**b
1073741824000000000000000000000000000000
print(a+b)
50
#ASSIGNMENT OPERATORS
a=4
b=5
a+=b
a
9
a-=b
a
4
a*=b
a
20
a/=b
a
4.0
a//=b
a
0.0
a=20
b=5
a//=b
a
4
a%=b
a
4
a**=b
a
1024
#Logical Operators
a=8
b=9
a<b and a>b
False
a<=b and a>=b
False
a!=b and a==b
False
a<b or a>b
True
a<=b or a>=b
True
KeyboardInterrupt
a!=b or a==b
True
not True
False
not False
True
not true
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    not true
NameError: name 'true' is not defined. Did you mean: 'True'?
not false
Traceback (most recent call last):
  File "<pyshell#45>", line 1, in <module>
    not false
NameError: name 'false' is not defined. Did you mean: 'False'?
not(a<=b and a>=b)
True
not(a<=b or a>=b)
False
#IDENTITY OPERATORS
a=10
b=20
a is b
False
a is not b
True
b is a
False
b is not a
True
a=4
b=4
a is b
True
a is not b
False
#MEMBERSHIP OPERATORS
a=1,2,3,4,5,6,7,8,9,10
1 in a
True
11 in a
False
10 not in a
False
11 not in a
True
#Comparision Operators
a=4
b=7
a<b
True
a>b
False
a<=b
True
a>=b
False
>>> a!=b
True
>>> a==b
False
>>> #Bitwise operators
>>> a=14
>>> b=15
>>> a&b
14
>>> a|b
15
>>> ~a
-15
>>> ~b
-16
>>> a=-7
>>> ~a
6
>>> ~b
-16
>>> a^b
-10
>>> a<<2
-28
>>> a>>2
-2
>>> b<<3
120
>>> b>>3
1
