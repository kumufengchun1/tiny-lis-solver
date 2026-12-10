import os
from bisect import*
l=os.listdir('/input')[0]
d=map(int,open('/input/'+l).read().split())
t=open('/output/'+l[:-2]+'out','w').write
for z in range(next(d)):
 r=[]
 for z,m in zip(range(next(d)),d):i=bisect_left(r,m);r[i:i+1]=m,
 t(f'{len(r)}\n')