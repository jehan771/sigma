import os,math
def F(n,L):
 d=n-1;s=0
 while d%2<1:d//=2;s+=1
 for a in range(2,38):
  x=pow(a,d,n)
  if x>1:
   for r in range(s):
    if x==n-1:break
    x=x*x%n
   else:break
 else:L+=n,;return
 for c in range(1,9):
  y=r=q=g=1
  while g<2:
   x=y
   for i in range(r):y=(y*y+c)%n
   for k in range(0,r,32):
    z=y
    for i in range(32):y=(y*y+c)%n;q=q*(x-y)%n
    g=math.gcd(q,n)
    if g>1:break
   r+=r
  if g<n:break
  g=1
  while g<2:
   z=(z*z+c)%n;g=math.gcd(x-z,n)
  if g<n:break
 F(g,L);F(n//g,L)
def S(n):
 s=1
 for p in range(2,38):
  t=1
  while n%p<1:n//=p;t=t*p+1
  s*=t
 if n>1:
  L=[];F(n,L)
  for p in set(L):s*=~-p**-~L.count(p)//(p-1)
 return s
e=os.getenv
i=e('MAKEFUN_INPUT_DIR','/input')
f=os.listdir(i)[0]
a=map(int,open(i+'/'+f).read().split());next(a)
open(e('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write('\n'.join(str(S(x))for x in a)+'\n')