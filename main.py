import os
from bisect import*
f=os.listdir('/input')[0]
d=map(int,open('/input/'+f).read().split())
w=open('/output/'+f[:-3]+'.out','w').write
for _ in range(next(d)):
 t=[]
 for _,x in zip(range(next(d)),d):i=bisect_left(t,x);t[i:i+1]=x,
 w(f'{len(t)}\n')