from bisect import bisect_left as b
import os
i,d=os.environ.get('MAKEFUN_INPUT_DIR','/input'),os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(i)[0];t=open(i+'/'+n).read().split();a=[];p=1
while p<len(t):
 r=[]
 for x in map(int,t[p+1:p+1+int(t[p])]):j=b(r,x);r[j:j+1]=[x]
 p+=int(t[p])+1;a+=str(len(r)),
open(d+'/'+n[:-3]+'.out','w').write('\n'.join(a))
