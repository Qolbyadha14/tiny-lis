from bisect import*
import os
f=os.listdir('/input')[0]
n=map(int,open('/input/'+f).read().split())
os.makedirs('/output',exist_ok=1)
w=open('/output/'+f[:-2]+'out','w')
for _ in' '*next(n):
 d=[]
 for _ in' '*next(n):
  j=bisect_left(d,x:=next(n));d[j:j+1]=x,
 print(len(d),file=w)
