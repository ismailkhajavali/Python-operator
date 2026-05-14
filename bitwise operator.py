Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #bitwise operator
>>> a=3
>>> b=6
>>> bin(3)
'0b11'
>>> bin(6)
'0b110'
>>> a&b
2
>>> #example2
>>> x=8
>>> y=9
>>> bin(8)
'0b1000'
>>> bin(9)
'0b1001'
>>> x&y
8
>>> #bitwise OR operator
>>> a=4
>>> b=6
>>> bin(a)
'0b100'
>>> bin(b)
'0b110'
>>> a|b
6
#example1
x=8
y=10
bin(x)
'0b1000'
bin(y)
'0b1010'
x|y
10
#bitwise ~ operator
a=6
~a
-7
#bitwise ^ operator
a=6
b=8
a^b
14
#example 1
a=2
b=4
a^b
6
#bitwise leftshift[<<]
a=6
a<<3
48
#bitwise rightshift[>>]
b=7
b>>4
0
b>>2
1
x=8
x>>3
1
