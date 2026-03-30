Python 3.12.1 (tags/v3.12.1:2305ca5, Dec  7 2023, 22:03:25) [MSC v.1937 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#indexing
a="vijayawada"
a[1]
'i'
a[5]
'a'
a[3]
'a'
a[0]
'v'
a[1]
'i'
a="i am in calss"
a[2]+a[3]
'am'
a[5]+a[6]
'in'
a[1]
' '
a[4]
' '
a[7]
' '
a[1]+a[4]+a[7]
'   '
a=time is very precious
SyntaxError: invalid syntax
a="time is very precious"
a[1]
'i'
a[2]
'm'
a[3]
'e'
a[0]
't'
a[1]+a[2]
'im'
a[9]+a[10]+a[11]+a[12]
'ery '
a[8]+a[9]+a[10]+a[11]
'very'
'very'
'very'
a[13]+a[14]+a[15]+a[16]+a[17]+a[18]+a[19]+a[20]
'precious'

a[0]+a[1]+a[2]+a[3]
'time'
b="i love python"
b[-10]+b[-9]+b[-8]+b[-7]
'ove '
b[-11]+b[-10]+b[-9]+b[-8]
'love'
b[-1]+b[-2]+b[-3]+b[-4]+b[-5]+b[-6]
'nohtyp'
b[0]+b[-1]+b[-2]+b[-3]+b[-4]+b[-5]+b[-6]

'inohtyp'
b[0]+b[-1]+b[-2]+b[-3]+b[-4]+b[-5]+b[-6]
'inohtyp'
b[-6]+b[-5]+b[-4]+b[-3]+b[-2]+b[-1]
'python'
c="vizag is a cityof destiny"
c[-7]+c[-6]+c[-5]+c[-3]+c[-2]+c[-1]
'desiny'
c[-7]+c[-6]+c[-5]+c[-3]+c[-2]+c[-1]
c="vizag is a cityof destiny"
c="vizag is a cityof destiny"
SyntaxError: multiple statements found while compiling a single statement
c="vizag is a cityof destiny"

c="vizag is a cityof destiny"
c="vizag is a city of destiny"
>>> c[-7]+c[-6]+c[-5]+c[-3]+c[-2]+c[-1]
'desiny'
>>> #slicing
>>> a="codegnan"
>>> a[0]+a[1]+a[2]+a[3]
'code'
>>> a[0:3]
'cod'
>>> a[0:4]
'code'
>>> a[4:8]
'gnan'
>>> a[:8]
'codegnan'
>>> a[4:]
'gnan'
>>> a="work until you succeed"
>>> a[0:4]
'work'
>>> a[10:13]
' yo'
>>> a[11:14]
'you'
>>> a[6:11]
'ntil '
>>> a[5:10]
'until'
>>> a[16:22]
'ucceed'
>>> a[15:22]
'succeed'
>>> a="codegnan it solutions"
>>> a=[-1:-9]
SyntaxError: invalid syntax
>>> a=-[1:9]
SyntaxError: invalid syntax
>>> a=[-9:-1]
SyntaxError: invalid syntax
>>> a[-9:-1]
'solution'
>>> a[-9]
's'
>>> a[-9:]
'solutions'
>>> a[-21:-13]
'codegnan'
