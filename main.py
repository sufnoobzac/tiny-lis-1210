import bisect,os
p=os.listdir("/input")[0]
t=iter(map(int,open("/input/"+p).read().split()))
o=open("/output/"+p[:-2]+"out","w")
for _ in range(next(t)):
 a=[]
 for _ in range(next(t)):x=next(t);j=bisect.bisect_left(a,x);a[j:j+1]=x,
 print(len(a), file=o)