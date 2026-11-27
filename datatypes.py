Python 3.13.9 | packaged by Anaconda, Inc. | (main, Oct 21 2025, 19:09:58) [MSC v.1929 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a=5
type(a)
<class 'int'>
b=6.7
type(b)
<class 'float'>
c="string"
type(c)
<class 'str'>
d=6+7j
type(c)
<class 'str'>
e=8j+7
type(e)
<class 'complex'>
f=9j
type(f)
<class 'complex'>
k=j
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    k=j
NameError: name 'j' is not defined
l=True
type(l)
<class 'bool'>
m=False(m)
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    m=False(m)
NameError: name 'm' is not defined
>>> m=False
>>> type(m)
<class 'bool'>
>>> n=true
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    n=true
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> o=false
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    o=false
NameError: name 'false' is not defined. Did you mean: 'False'?
>>> p='string'
>>> type(p)
<class 'str'>
>>> q="Yoshitha"
>>> type(q)
<class 'str'>
>>> r='"Bhavya"'
>>> type(r)
<class 'str'>
>>> s='''Chunduru'''
>>> type(s)
<class 'str'>
>>> t='"Yoshi'"
SyntaxError: unterminated string literal (detected at line 1)
