Python 3.13.9 | packaged by Anaconda, Inc. | (main, Oct 21 2025, 19:09:58) [MSC v.1929 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#INDEXING
#POSITIVE INDEXING
a="Khammam"
a[0]
'K'
a[1]
'h'
a[2]
'a'
a[3]
'm'
a[4]
'm'
>>> a[5]
'a'
>>> a[6]
'm'
>>> a[7]
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    a[7]
IndexError: string index out of range
>>> a[0]+a[1]+a[3]+a[4]+a[5]+a[6]
'Khmmam'
>>> a[0]+a[1]+a[2]+a[3]+a[4]+a[5]+a[6]
'Khammam'
>>> #Negative slicing
>>> a[-1]
'm'
>>> a[-2]
'a'
>>> a[-3]
'm'
>>> a[-4]
'm'
>>> a[-5]
'a'
>>> a[-6]
'h'
>>> a[-7]
'K'
>>> a[-7]+a[-6]+a[-5]+a[-4]
'Kham'
