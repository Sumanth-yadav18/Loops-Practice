#PATTERNS PRINTING
'''
**********
**********
**********
**********
**********
n=int(input())
for i in range(1,n+1):
    for j in range(1,n+1):
        print('**',end='')
    print()

@ * @ * @ 
@ * @ * @ 
@ * @ * @ 
@ * @ * @ 
@ * @ * @ 

n=int(input())
for row in range(1,n+1):
    for col in range(1,n+1):
        if col%2!=0:
            print('@',end=' ')
        else:
            print('*',end=' ')
    print()

* @ * @ * 
@ * @ * @ 
* @ * @ * 
@ * @ * @ 
* @ * @ * 

n=int(input())
for row in range(1,n+1):
    for col in range(1,n+1):
        if row%2!=0:
            if col%2!=0:
                print('*',end=' ')
            else:
                print('@',end=' ')
        else:
            if col%2==0:
                print('*',end=' ')
            else:
                print('@',end=' ')
    print()
# * * * * 
* # * * * 
* * # * * 
* * * # * 
* * * * # 

n=int(input())
for row in range(1,n+1):
    for col in range(1,n+1):
        if col==row:
            print('#',end=' ')
        else:
            print('*',end=' ')
    print()

*       * 
  *   *   
    *     
  *   *   
*       * 

n=int(input())
for row in range(1,n+1):
    for col in range(1,n+1):
        if row+col==n+1 or row==col:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

* 
* * 
* * * 
* * * * 
* * * * * 
n=int(input())
st=1
for row in range(1,n+1):
    for st in range(1,st+1):
        print('*',end=' ')
    print()
    st+=1

* * * * * 
* * * * 
* * * 
* * 
* 
n=int(input())
st=n
for row in range(1,n+1):
    for st in range(1,st+1):
        print('*',end=' ')
    print()
    st-=1

* * * * * 
  * * * * 
    * * * 
      * * 
        * 

n=int(input())
sp=0
st=n
for row in range(1,n+1):
    for sp in range(1,sp+1):
        print(' ',end=' ')
    for st in range(1,st+1):
        print('*',end=' ')
    print()
    st-=1
    sp+=1

          
        * 
      * * 
    * * * 
  * * * * 
n=int(input())
sp=n
st=0
for row in range(1,n+1):
    for sp in range(1,sp+1):
        print(' ',end=' ')
    for st in range(1,st+1):
        print('*',end=' ')
    print()
    sp-=1
    st+=1

          * 
        * * * 
      * * * * * 
    * * * * * * * 
  * * * * * * * * * 
    * * * * * * * 
      * * * * * 
        * * * 
          * 
n=int(input())
sp=n//2
st=1
for row in range(1,n+1):
    for sp in range(1,sp+1):
        print(' ',end=' ')
    for st in range(1,st+1):
        print('*',end=' ')
    print()
    if row<n//2:
        sp-=1
        st+=2
    else:
        sp+=1
        st-=2

          * 
        *   * 
      *       * 
    *           * 
  *               * 
    *           * 
      *       * 
        *   * 
          * 
n=int(input())
sp=n//2
st=1
for row in range(1,n+1):
    for spa in range(1,sp+1):
        print(' ',end=' ')
    for sta in range(1,st+1):
        if sta==1 or sta==st:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()
    if row<n//2:
        sp-=1
        st+=2
    else:
        sp+=1
        st-=2


* * * * * 
*       * 
*       * 
*       * 
* * * * * 
n=int(input())
for row in range(1,n+1):
    for col in range(1,n+1):
        if row==1 or row==n:
            print('*',end=' ')
        elif col==1 or col==n:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

*         
* *       
*   *     
*     *   
* * * * * 
n=int(input())
for row in range(1,n+1):
    for col in range(1,n+1):
        if col==1 or row==n:
            print('*',end=' ')
        elif row==col:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

          1 
        1 2 3 
      1 2 3 4 5 
    1 2 3 4 5 6 7 
  1 2 3 4 5 6 7 8 9 
    1 2 3 4 5 6 7 
      1 2 3 4 5 
        1 2 3 
          1 
            
n=int(input())
sp=n//2
st=1
for row in range(1,n+1):
    dummy=1
    for sp in range(1,sp+1):
        print(' ',end=' ')
    for st in range(1,st+1):
        print(dummy,end=' ')
        dummy+=1
    print()
    if row<n//2:
        sp-=1
        st+=2
    else:
        sp+=1
        st-=2

          A 
        A B C 
      A B C D E 
    A B C D E F G 
  A B C D E F G H I 
    A B C D E F G 
      A B C D E 
        A B C 
          A             
n=int(input())
sp=n//2
st=1
for row in range(1,n+1):
    dummy=1
    for sp in range(1,sp+1):
        print(' ',end=' ')
    for st in range(1,st+1):
        print(chr(64+dummy),end=' ')
        dummy+=1
    print()
    if row<n//2:
        sp-=1
        st+=2
    else:
        sp+=1
        st-=2
'''
