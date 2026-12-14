import os
from bisect import bisect_left as c
t,=os.listdir('/input')
n=map(int, open('/input/'+t).read().split())
i= []
next(n)
for a in n:
 r= []
 while a:a-=1;s=c(r, y:=next(n));r[s:s+1]=y,
 i+=str(len(r)),
 open('/output/'+t[:-2]+'out','w').write('\n'.join(i))