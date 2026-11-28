Python 3.13.9 | packaged by Anaconda, Inc. | (main, Oct 21 2025, 19:09:58) [MSC v.1929 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#SLICING is defined as process of extracting a specific portion or range of elements from a sequence (such as a string, list, or tuple) using index positions
#Positive slicing
a="Classmate"
a{0:]
SyntaxError: closing parenthesis ']' does not match opening parenthesis '{'
a[0:]
'Classmate'
a[:10]
'Classmate'
a[0:6]
'Classm'
a[0:5]
'Class'
a[5:9]
'mate'
a[0:7]
'Classma'
a[2:8]
'assmat'
a="I love to explore places"
a[0:]
'I love to explore places'
a[1]
' '
a[2:6]
'love'
a[7:9]
'to'
a[10:17]
'explore'
a[18:22]
'plac'
a[18:23]
'place'
a="Hey, whatsapp"
a=a[0:3]
a[0:3]
'Hey'
a[0:4]
'Hey'
a[0:5]
'Hey'
a[0:6]
'Hey'
a=Hey, What's app"
SyntaxError: unterminated string literal (detected at line 1)
a="Hey, What's app"
a[0:3]
'Hey'
a[0:4]
'Hey,'
a[0:9]
'Hey, What'
a[9]
"'"
x="!@# %$^&*"
>>> x[0:]
'!@# %$^&*'
>>> x[1]
'@'
>>> a="Hyderabad is city of exploring"
>>> a[0:]
'Hyderabad is city of exploring'
>>> a[0:11]
'Hyderabad i'
>>> a[0:10]
'Hyderabad '
>>> a[6:9]
'bad'
>>> a[8:22}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '['
>>> a[8:22]
'd is city of e'
>>> #Negative slicing
>>> 
>>> a="Art Work"
>>> a[-8:]
'Art Work'
>>> a[:-1]
'Art Wor'
>>> a[-1:-3]
''
>>> a[-4:-8]
''
>>> #error
>>> a[-8:-4]
'Art '
