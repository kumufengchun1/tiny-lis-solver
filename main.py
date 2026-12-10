import os
from bisect import*
q=os.listdir('/input')[0]
g=map(int,open('/input/'+q).read().split())
h=open('/output/'+q[:-2]+'out','w').write
for k in range(next(g)):
 j=[]
 for k,n in zip(range(next(g)),g):p=bisect_left(j,n);j[p:p+1]=n,
 h(f'{len(j)}\n')