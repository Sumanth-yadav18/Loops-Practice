#FOR LOOP
#FOR LOOP WITH CDT-->FOR LOOP WITH RANGE-->FOR LOOP WITH RANGE & COLLECTION
#FOR-ELSE-->NESTED FOR LOOP
#FOR LOOP WITH CDT
'''
s=input()
for ele in s:
    print(ele)


l=[10,20,30,'hi',['bey',89],88]
for ele in l:
    print(ele)

t=(10,20,33,44,'ramu')
for ele in t:
    print(ele)
    
sett={11,22,33,44,55,'bey'}
for ele in sett:
    print(ele)

d={'name':'sumanth','age':22,'role':'full stack devloper'}
for key,value in d.items():
    print(key,value)
'''
#how many elements are present in string
'''
s=input('enter string : ')
c=0
for ele in s:
    c+=1
print(f'total ele count is {c}')
'''
#how many digits are present in given string
'''
s=input('enter string : ')
d=0
for ele in s:
    if ele.isdigit():
        d+=1
print(f'total digit count is {d}')
'''
#how many integers present in given list
'''
l=eval(input('enter list : '))
d=0
for ele in l:
    if isinstance(ele,int):
        d+=1
print(f'total integers count is {d}')
'''
#sum of digits present in string
'''
s=input('enter str : ')
summ=0
for ele in s:
    if ele.isdigit():
        summ+=int(ele)
print(f'sum of digits is {summ}')
'''
#sum of integers in list
'''
l=eval(input('list : '))
summ=0
for ele in l:
    if isinstance(ele,int):
        summ+=ele
print(f'sum of digits is {summ}')
'''
#sum of even digits present in string
'''
s=input('string : ')
summ=0
for ele in s:
    if ele.isdigit() and ele in '2468':
        summ+=int(ele)
print(f'sum of even digits is {summ}')
'''
#sum of odd integers in list
'''
l=eval(input('enter list : '))
summ=0
for ele in l:
    if isinstance(ele,int):
        if ele%2!=0:
            summ+=ele
print(f'sum of odd digits is {summ}')
'''
#how many special characters present in string
'''
s=input('enter string : ')
c=0
for ele in s:
    if ele.isalnum()==False:
        c+=1
print(f'special characters is {c}')
'''
#wap to find how many digits,alphabets,special characters present in string
'''
s=input('enter string : ')
dc=0
ac=0
sc=0
for ele in s:
    if ele.isdigit():
        dc+=1
    elif ele.isalpha():
        ac+=1
    else:
        sc+=1
print(f'digits count is {dc}')
print(f'alphabets count is {ac}')
print(f'special characters count is {sc}')
'''

#FOR LOOP WITH RANGE
#sum of n nums
'''
n=int(input('enter N : '))
summ=0
for num in range(1,n+1):
    summ+=num
print(f'total summ of n is {summ}')
'''
#wap to find factorial of given number
'''
n=int(input('N : '))
fact=1
for num in range(2,n+1):
    fact*=num
print(fact)
'''
#given num is perfect num or num
'''
n=int(input('enter num : '))
rem=0
for num in range(1,n//2+1):
    if n%num==0:
        rem+=num
if n==rem:
    print(f'{n} is perfect number')
else:
    print(f'{n} is not perfect number')
'''
#FOR LOOP WITH RANGE & CDT
#how many vowels present in string
'''
s=input()
c=0
v='AEIOUaeiou'
for ele in s:
    if ele in v:
        c+=1
print(f'vowels are {c}')
'''
#wap to print vowels and index position
'''
s=input()
v='AEIOUaeiou'
for ip in range(len(s)):
    if s[ip] in v:
        print(ip,s[ip])
'''
#wap to print how many consonents present
'''
s=input()
c=0
v='AEIOUaeiou'
for ip in range(len(s)):
    if s[ip].isalpha() and s[ip] not in v:
        c+=1
print(f'total consonents is {c}')
'''
#WAP TO PRINT EVEN INDEX POSITION CONSONENTS
'''
s=input()
for ip in range(2,len(s),2):
    if s[ip].isalpha() and s[ip] not in "AEIOUaeiou":
        print(ip,s[ip])
'''
#how many substrings present in string
'''
s=input('s : ')
ss=input('ss : ')
ssc=0
for ip in range (len(s)):
    if ss==s[ip:ip+(len(ss)):1]:
        ssc+=1
print(ssc)
'''
#sum of even digits present in odd IP
'''
s=input()
summ=0
for ip in range(1,len(s),2):
    if s[ip].isdigit() and int(s[ip])%2==0:
        summ+=int(s[ip])
print(f'sum is {summ}')
'''
#how many odd digits present in even ip
'''
s=input()
c=0
for ip in range(2,len(s),2):
    if s[ip].isdigit and int(s[ip])%2!=0:
        c+=1
print(f'total odd digits count in even IP is {c}')
'''
#[10,20,30,40,50,60]->[20,10,40,30,60,50]
'''
l=eval(input('enter list : '))
for ip in range(1,len(l),2):
    l[ip],l[ip-1]=l[ip-1],l[ip]
print(l)
'''
#reverse a given string
'''
s=input()
#print(s[::-1])
#for ip in range(len(s)-1,-1,-1):
#    print(s[ip])
for ip in range(-1,-(len(s)+1),-1):
    print(s[ip])
'''
#check given number is perfect square or not
'''
n=int(input())
for num in range(n+1):
    if num**2==n:
        print(f'{n} is perfect square')
        break
else:
    print(f'{n} is not perfect square')
'''
#check given number is perfect cube or not
'''
n=int(input())
for num in range(n+1):
    if num**3==n:
        print(f'{n} is perfect cube')
        break
else:
    print(f'{n} is not perfect cube')
'''

#FOR ELSE
#wap to print prime number
'''
n=int(input())
if n>1:
    for i in range(2,n//2+1):
        if n%i==0:
            print('not prime')
            break
    else:
        print('prime num')
else:
    print('not prime')
'''
#WAP TO CHECK DOES ALL DIGITS HAVE ARE EVEN OR NOT IN LIST
'''
l=eval(input('enter list : '))
for ele in l:
    if ele %2!=0:
        print('odd also have')
        break
else:
    print('has only even ')
'''
# composite or not
'''
n=int(input())
for i in range(2,n//2+1):
    if n%i==0:
        print(f'{n} discrum num')
        break
else:
    print(f'{n} is not discrum number')
'''















