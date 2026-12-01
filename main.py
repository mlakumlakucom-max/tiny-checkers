import json,os
from urllib.request import*
E=os.environ['MAKEFUN_ENV_URL']
R=[i//4 for i in range(32)]
F=[(i&3)*2+(i//4&1) for i in range(32)]
N=[]
for i in range(32):
 r,f=R[i],F[i];n=[]
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   p,q=r+2*a,f+2*b;l=p*4+(q-(p&1))//2 if 0<=p<8 and 0<=q<8 else -1
   n.append((a,x*4+(y-(x&1))//2,l))
 N.append(n)
M=[(7-R[i])*4+(F[i]-((7-R[i])&1))//2 for i in range(32)]
V=[R[i]*7+(2 if 2<=F[i]<=5 else 0) for i in range(32)]
K=[6-abs(F[i]-3)-abs(R[i]-3) for i in range(32)]
T=[[0]*32 for _ in range(5)]
for i in range(32):
 T[3][i]=100+V[i];T[4][i]=200+K[i];T[1][i]=-100-V[M[i]];T[0][i]=-200-K[M[i]]
L=25000
C=[0]
D={}
G={}
class A(Exception):pass
def n(i):return 'abcdefgh'[F[i]]+str(R[i]+1)
def x(s):
 f=ord(s[0])-97;r=int(s[1])-1;return r*4+(f-(r&1))//2
def j(b,i,p,s,a,c,o):
 for d,m,l in N[i]:
  if(p==1 and d<0)or(p==-1 and d>0)or l<0:continue
  e=b[m]
  if e*s<0 and b[l]==0:
   b[i]=0;b[m]=0;b[l]=p
   if(p==1 and R[l]==7)or(p==-1 and R[l]==0):o.append((a+(l,),c+(m,)))
   else:
    z=len(o);j(b,l,p,s,a+(l,),c+(m,),o)
    if len(o)==z:o.append((a+(l,),c+(m,)))
   b[i]=p;b[m]=e;b[l]=0
def g(b,s,q=0):
 c=[];v=[] if not q else 0
 for i,p in enumerate(b):
  if p*s<=0:continue
  for d,m,l in N[i]:
   if(p==1 and d<0)or(p==-1 and d>0):continue
   e=b[m]
   if e==0:
    if not q:v.append(((i,m),()))
   elif e*s<0 and l>=0 and b[l]==0:j(b,i,p,s,(i,),(),c);break
 return c if c or q else v
def h(b,s):
 for i,p in enumerate(b):
  if p*s>0:
   for d,m,l in N[i]:
    if(p==1 and d<0)or(p==-1 and d>0):continue
    if b[m]==0:return 1
 return 0
def e(b,s):
 t=0
 for i,p in enumerate(b):t+=T[p+2][i]
 return t*s
def o(m,b,s,k=None):
 def z(m):
  a,c=m;v=10*len(c)
  for w in c:v+=3 if abs(b[w])==2 else 1
  p=b[a[0]]
  if(p==1 and R[a[-1]]==7)or(p==-1 and R[a[-1]]==0):v+=5
  if k is not None and m==k:v+=4
  return v
 return sorted(m,key=z,reverse=1)
def y(b,m):
 a,c=m;p=b[a[0]];b[a[0]]=0
 for w in c:b[w]=0
 if(p==1 and R[a[-1]]==7)or(p==-1 and R[a[-1]]==0):p=2 if p==1 else -2
 b[a[-1]]=p
def q(b,s,a,z):
 C[0]+=1
 if C[0]>L:raise A
 c=g(b,s,1)
 if not c:return -100000 if not h(b,s) else e(b,s)
 r=-1000000
 for m in o(c,b,s):
  d=b[:];y(d,m);v=-q(d,-s,-z,-a)
  if v>r:r=v
  if r>a:a=r
  if a>=z:break
 return r
def S(b,s,d,a,z,p):
 C[0]+=1
 if C[0]>L:raise A
 m=g(b,s)
 if not m:return -10000+p
 if d<=0:
  if not[m for m in m if m[1]]:return e(b,s)
  return q(b,s,a,z)
 k=(tuple(b),s);t=D.get(k)
 if t and t[0]>=d:
  f,v=t[1],t[2]
  if f==0:return v
  if f==1 and v>a:a=v
  if f==2 and v<z:z=v
  if a>=z:return v
 m=o(m,b,s,G.get(p))
 if t:
  w=t[3]
  if w in m:m.remove(w);m.insert(0,w)
 r=-1000000;w=m[0];a0=a
 for u,mv in enumerate(m):
  c=b[:];y(c,mv)
  if u>=3 and not mv[1] and d>=3:
   v=-S(c,-s,d-2,-z,-a,p+1)
   if v>a:v=-S(c,-s,d-1,-z,-a,p+1)
  else:v=-S(c,-s,d-1,-z,-a,p+1)
  if v>r:r=v;w=mv
  if r>a:a=r
  if a>=z:
   if not mv[1]:G[p]=mv
   break
 f=0
 if r<=a0:f=2
 elif r>=z:f=1
 D[k]=(d,f,r,w)
 if len(D)>200000:D.clear()
 return r
def B(b,s,lg):
 r=[]
 for m in lg:
  a=tuple(x(m[i:i+2])for i in range(0,len(m),2));c=[]
  for u,v in zip(a,a[1:]):
   if abs(R[v]-R[u])==2:
    t=(R[u]+R[v])//2;w=(F[u]+F[v])//2;c.append(t*4+(w-(t&1))//2)
  r.append((a,tuple(c)))
 if len(r)==1:return lg[0]
 w=r[0];C[0]=0
 for d in range(1,13):
  try:
   u=None;a=-1000000
   for m in o(r,b,s):
    c=b[:];y(c,m);v=-S(c,-s,d-1,-1000000,-a,1)
    if u is None or v>u[0]:u=(v,m)
    if v>a:a=v
   w=u[1]
  except A:break
 return ''.join(n(i)for i in w[0])
def P(p):
 f,v,_=p.split();b=[]
 for c in f:b.append({'.':0,'b':1,'B':2,'w':-1,'W':-2}[c])
 return b,1 if v=='b' else -1
def t(p,d):
 q=Request(E+p,data=json.dumps(d).encode(),headers={'content-type':'application/json'})
 with urlopen(q)as r:return json.load(r)
def main():
 while 1:
  g=t('/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':
   b,s=P(g['position']);g=t('/move',{'game':g['game'],'move':B(b,s,g['legal_moves'])})
if __name__=='__main__':main()
