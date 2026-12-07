import json,os,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL")or exit("no env")
Y=[-1]*128;Z=[-1]*128;D=((1,-1),(1,1),(-1,-1),(-1,1));A=[0,0,2,4,7,11,16,0];M=[0]*32;G=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);v=A[r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f in(0,7):v-=1
 if r==0:v+=8 if f in(2,6) else 4 if f==4 else 0
 M[q]=v;c=min(f,7-f)+min(r,7-r);G[q]=3*c-6
 for d in range(4):
  a,b=D[d];x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:Y[q*4+d]=x*4+(y>>1)
  x+=a;y+=b
  if 0<=x<8 and 0<=y<8:Z[q*4+d]=x*4+(y>>1)
H={};N=0;B=2e4;W=-100000
class X(Exception):pass
def K(s,h):return(s==0 and h>=28)or(s==1 and h<4)
def V(b,w,k,s):
 m=p=0
 for z,n in((b,1),(w,-1)):
  while z:
   t=z&-z;q=t.bit_length()-1;z^=t;e=q if n>0 else 31-q
   if k>>q&1:m+=n*130;p+=n*G[e]
   else:m+=n*100;p+=n*M[e]
 c=(b|w).bit_count();v=m+p+m*(24-c)//96
 return v if s==0 else -v
def U(a,q,g,f,l,o,t,n,v,s):
 e=False
 for d in range(f,l+1):
  h=Z[q*4+d]
  if h<0 or o>>h&1:continue
  i=Y[q*4+d]
  if not t>>i&1:continue
  e=True;c=n|1<<i
  if not g and K(s,h):v.append(a|(h<<5)|(c<<10)|(1<<42))
  else:U(a,h,g,f,l,o^1<<i,t^1<<i,c,v,s)
 if not e and n:v.append(a|(q<<5)|(n<<10))
def g(b,w,k,s):
 o=b if s==0 else w;t=w if s==0 else b;u=b|w;v=[];z=o
 while z:
  i=z&-z;q=i.bit_length()-1;z^=i;j=k>>q&1;f,l=(0,3)if j else(0,1)if s==0 else(2,3);U(q,q,j,f,l,u^i,t,0,v,s)
 if v:return v
 z=o
 while z:
  i=z&-z;q=i.bit_length()-1;z^=i;j=k>>q&1;f,l=(0,3)if j else(0,1)if s==0 else(2,3)
  for d in range(f,l+1):
   h=Y[q*4+d]
   if h<0 or u>>h&1:continue
   c=1 if not j and K(s,h)else 0
   v.append(q|(h<<5)|(c<<42))
 return v
def A(b,w,k,s,m):
 f=m&31;t=m>>5&31;c=m>>10&2**32-1;r=m>>42&1
 if s==0:b=(b^1<<f^1<<t)&~c;w&=~c
 else:w=(w^1<<f^1<<t)&~c;b&=~c
 d=k>>f&1;k=k&~(1<<f)&~c
 if r or d:k|=1<<t
 return b,w,k
def C(m,k):
 v=30 if m>>42&1 else 0;c=m>>10&2**32-1
 while c:
  t=c&-c;q=t.bit_length()-1;c^=t;v+=130 if k>>q&1 else 100
 return v
def O(x,t,k):return sorted(x,key=lambda m:-(m==t)*9999-C(m,k))
def S(b,w,k,s,d,a,e,p,q):
 global N;N+=1
 if N>B:raise X
 if q>=40:return 0
 if d<=0:return Q(b,w,k,s,a,e,p,q)
 y=b|(w<<32)|(k<<64)|(s<<96);t=H.get(y);n=0
 if t and t[1]>=d:
  if t[2]==1:return t[0]
  if t[2]==2 and t[0]>a:a=t[0]
  elif t[2]==3 and t[0]<e:e=t[0]
  if a>=e:return t[0]
  n=t[3]
 x=g(b,w,k,s)
 if not x:return W+p
 x=O(x,n,k);v=W;z=x[0];o=a
 for m in x:
  j,l,h=A(b,w,k,s,m);r=m>>10&2**32-1
  u=-S(j,l,h,1-s,d-1,-e,-o,p+1,0 if r else q+1)
  if u>v:v=u;z=m
  if u>o:o=u
  if o>=e:break
 if len(H)<200000:H[y]=(v,d,3 if v<=a else 2 if v>=e else 1,z)
 return v
def Q(b,w,k,s,a,e,p,q):
 global N;N+=1
 if N>B:raise X
 if q>=40:return 0
 v=V(b,w,k,s)
 if v>=e:return e
 if v>a:a=v
 x=g(b,w,k,s)
 if not x:return W+p
 x=[m for m in x if m>>10&2**32-1]
 if not x:return a
 for m in O(x,0,k):
  j,l,h=A(b,w,k,s,m);u=-Q(j,l,h,1-s,-e,-a,p+1,0)
  if u>a:a=u
  if a>=e:break
 return a
def R(b,w,k,s,q):
 global N;z=g(b,w,k,s)
 if len(z)==1:return z[0]
 y=z[0]
 for d in range(1,30):
  N=0
  try:
   a=W;e=-W;c=y;v=W
   for m in O(z,0,k):
    j,l,h=A(b,w,k,s,m);r=m>>10&2**32-1
    u=-S(j,l,h,1-s,d-1,-e,-a,1,0 if r else q+1)
    if u>v:v=u;c=m
    if u>a:a=u
   y=c
  except X:break
 return y
def p(h,o):
 r=u.Request(E+h,json.dumps(o).encode(),{"content-type":"application/json"})
 with u.urlopen(r)as s:return json.load(s)
def T(x):
 b=w=k=0
 for i,c in enumerate(x):
  if c=='b':b|=1<<i
  elif c=='B':b|=1<<i;k|=1<<i
  elif c=='w':w|=1<<i
  elif c=='W':w|=1<<i;k|=1<<i
 return b,w,k
F="abcdefgh"
def I(n):return (int(n[1])-1)*4+(F.index(n[0])>>1)
while True:
 gm=p("/game",{})
 if gm["status"]=="done":break
 while gm["status"]=="your_move":
  t=gm["position"].split();b,w,k=T(t[0]);s=0 if t[1]=="b" else 1;q=int(t[2]);L=gm["legal_moves"];Dm={}
  for mv in L:
   z=[mv[i:i+2]for i in range(0,len(mv),2)];c=0
   for i in range(len(z)-1):
    a,n=z[i],z[i+1];f1=F.index(a[0]);r1=int(a[1])-1;f2=F.index(n[0]);r2=int(n[1])-1
    if abs(r2-r1)==2:c|=1<<((r1+r2)//2*4+((f1+f2)//2>>1))
   Dm[(I(z[0]),I(z[-1]),c)]=mv
  m=R(b,w,k,s,q);gm=p("/move",{"game":gm["game"],"move":Dm.get((m&31,(m>>5)&31,(m>>10)&2**32-1),L[0])})
