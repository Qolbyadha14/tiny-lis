from bisect import*;import os
f,=os.listdir('/input');a=map(int,open('/input/'+f).read().split());u=next;os.makedirs('/output',exist_ok=1);W=open('/output/'+f[:-2]+'out','w')
for _ in[0]*u(a):
 d=[]
 for x in map(u,[a]*u(a)):
  j=bisect(d,x-1);d[j:j+1]=x,
 print(len(d),file=W)