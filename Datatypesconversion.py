Python 3.13.9 | packaged by Anaconda, Inc. | (main, Oct 21 2025, 19:09:58) [MSC v.1929 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#Datatype conversion
int(8)
8
int(9.8)
9
int(10=1j)
SyntaxError: expression cannot contain assignment, perhaps you meant "=="?
int(10+1j)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int(10+1j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int("yOSHI")
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int("yOSHI")
ValueError: invalid literal for int() with base 10: 'yOSHI'
int(True)
1
int(False)
0
float(8)
8.0
float(9.0)
9.0
float(6+9j)
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    float(6+9j)
TypeError: float() argument must be a string or a real number, not 'complex'
float("yoshi")
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    float("yoshi")
ValueError: could not convert string to float: 'yoshi'
float(True)
1.0
float(False)
0.0
str(*)
SyntaxError: Invalid star expression
str(8)
'8'
str(9.0)
'9.0'
str(10+3j)
'(10+3j)'
str("string")
'string'
string(True)
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    string(True)
NameError: name 'string' is not defined. Did you forget to import 'string'?
string(False)
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    string(False)
NameError: name 'string' is not defined. Did you forget to import 'string'?
string("True")
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    string("True")
NameError: name 'string' is not defined. Did you forget to import 'string'?
bool(2)
True
bool(5)
True
bool(0)
False
bool(9.0)
True
bool(10+3j)
True
bool("False")
True
bool("True")
True
str(8)
'8'
str(9.0)
'9.0'
>>> str('yoshi')
'yoshi'
>>> str(10+5j)
'(10+5j)'
>>> str
<class 'str'>
(
>>> str(True)
'True'
>>> str(False)
'False'
>>> complex(8)
(8+0j)
>>> complex(9.0)
(9+0j)
>>> complex(9+2j)
(9+2j)
>>> complex("string")
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    complex("string")
ValueError: complex() arg is a malformed string
>>> complex(True)
(1+0j)
>>> complex(5)
(5+0j)
>>> complex(0)
0j
>>> complex(False)
0j
