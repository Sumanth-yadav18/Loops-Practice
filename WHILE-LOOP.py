#WHILE LOOP
#VOWELS AND THEIR ip
'''
s=input()
ip=0
while ip<len(s):
    if s[ip].isalpha() and s[ip] in 'AEIOUaeiou':
        print(s[ip],ip)
    ip+=1
'''
#perfect num or not
'''
n=int(input())
rem=0
i=1
while i<=n//2+1:
    if n%i==0:
        rem+=i
    i+=1
if n==rem:
    print(f'{n} is perfect num')
else:
    print(f'{n} is not perfect num')
'''
#sum of even digits present in odd IP of string
'''
s=input()
summ=0
ip=1
while ip<len(s):
    if s[ip].isdigit() and s[ip] in '2468':
        summ+=int(s[ip])
    ip+=2
print(summ)
'''
#sum of individual numbers
'''
n=int(input())
summ=0
dummy=n
while dummy>0:
    rem=dummy%10
    dummy//=10
    summ+=rem
print(f'sum of digits is {summ}')
'''
#REVERSE A GIVEN NUMBER WITHOUT TYPE CASTING
'''
n=int(input())
dummy=n
ans=0
while dummy>0:
    rem=dummy%10
    dummy//=10
    ans=ans*10+rem
print(f'reversed num is {ans}')
'''
#palindrome number or not
'''
n=int(input())
dummy=n
ans=0
while dummy>0:
    rem=dummy%10
    dummy//=10
    ans=ans*10+rem
if n==ans:
    print(f'{n} is palindrome')
else:
    print(f'{n} is not palindrome ')
'''
#amstrong number or not
'''
n=int(input())
dummy=n
ans=0
l=len(str(n))
while dummy>0:
    rem=dummy%10
    dummy//=10
    ans+=rem**l
if n==ans:
    print('amstrong num')
else:
    print('not amstrong num')
'''
#discrum num or not
'''
n=int(input())
dummy=n
l=len(str(n))
ans=0
while dummy>0:
    rem=dummy%10
    dummy//=10
    ans+=rem**l
    l-=1
if n==ans:
    print('discrum num')
else:
    print('not discrum num')
'''
#harshad number or not
'''
n=int(input())
dummy=n
summ=0
while dummy>0:
    rem=dummy%10
    dummy//=10
    summ+=rem
if n%summ==0:
    print('harshad num')
else:
    print('not harshad num')
'''
#tech num or not
'''
n=int(input())
num1=int(str(n)[0:len(str(n))//2:1])
num2=int(str(n)[len(str(n))//2::1])
ans=(num1+num2)**2
if n==ans:
    print('tech num')
else:
    print('not tech num')
'''
#remove substring from string
'''
s=input('str : ')
ss=input('sub str : ')
while ss in s:
    s=s.replace(ss,"",1)
if s=='':
    print(1)
else:
    print(s)
'''
#NESTED LOOPS
#FOR IN FOR,FOR IN WHILE, WHILE IN WHILE, WHILE IN FOR

#print prime nums in range
'''
n=int(input())
for i in range(n+1):
    if i>1:
        for j in range(2,i//2+1):
            if i%j==0:
                break
        else:
            print(i)
'''
#amstrong nums in given range
'''
n=int(input())
for i in range(n+1):
    dummy=i
    summ=0
    l=len(str(i))
    while dummy>0:
        rem=dummy%10
        dummy//=10
        summ+=rem**l
    if i==summ:
        print(i)
'''
#WAP to print nth prime number
'''
n=int(input())
c=0
i=1
while n>c:
    if i>1:
        for j in range(2,i//2+1):
            if i%j==0:
                break
        else:
            c+=1
    if n==c:
        print(f'{n}th prime num is {i}')
        break
    i+=1
'''
#WAP TO print 6th to 10th prime nums
'''
c=0
i=1
while c<10:
    if i>1:
        for j in range(2,i//2+1):
            if i%j==0:
                break
        else:
            c+=1
            if c>5:
                print(i)
    i+=1
'''
#wap to print every 2nd prime nums in given range
'''
sl=int(input('sl : '))
el=int(input('el : '))
c=0
for i in range(sl,el+1
               .,1):
    if i>1:
        for j in range(2,i//2+1):
            if i%j==0:
                break
        else:
            c+=1
            if c%2==0:
                print(i)
'''
#hai python -->['hai','python']
'''
s=input()
word=''
l=[]
for ele in s:
    if ele!=' ':
        word+=ele
    else:
        l.append(word)
        word=''
l.append(word)
print(l)
'''
#harshad--> h a h s
'''
s=input()
ip=0
up=1
ns=''
while ip<len(s):
    ns+=s[ip]
    ip+=up
    up+=1
print(ns)
'''
# python and django is easy to learn -->pytho@@a@@ dja@@o i##ea&y to lear@@
'''
s=input()
ns=''
ip=0
while ip<len(s):
    if s[ip]=='s':
        ns+="&"
        ip+=1
    elif s[ip]=='n':
        ns+='@@'
        ip+=2
    elif s[ip]=='i':
        ns+='###'
        ip+=3
    else:
        ns+=s[ip]
        ip+=1
print(ns)
'''
