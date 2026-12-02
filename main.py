import json as j,os,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL")
if not E:raise SystemExit
S=[-1]*128;J=[-1]*128;A=[0,0,2,4,7,11,16,0];M=[0]*32;G=[0]*32
for q in range(32):
 r,f=q>>2,(q&3)*2+(q>>2&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+(y>>1)
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:J[q*4+d]=x*4+(y>>1)
 m=A[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f in(0,7):m-=1
 if r==0:m+=8 if f in(2,6) else 4 if f==4 else 0
 M[q]=m;G[q]=3*(min(f,7-f)+min(r,7-r))-6
def V(B,W,K):
 t=p=0
 for X,s in((B,1),(W,-1)):
  m=X
  while m:
   b=m&-m;m^=b;q=b.bit_length()-1
   Q=q if s>0 else 31-q
   if K&b:t+=s*130;p+=s*G[Q]
   else:t+=s*100;p+=s*M[Q]
 n=(B|W).bit_count()
 return t+p+t*(24-n)//96
def w(q,k,D,o,t,T,a,m,s):
 y=0
 for d in D:
  l=J[q*4+d]
  if l<0 or o>>l&1:continue
  c=S[q*4+d]
  if not t>>c&1:continue
  y=1;v=T|1<<c
  if not k and(l>27 if s==0 else l<4):m.append((a+(l,),v))
  else:w(l,k,D,o&~(1<<c),t&~(1<<c),v,a+(l,),m,s)
 if not y and T:m.append((a,T))
def g(B,W,K,s):
 u=B if s==0 else W;e=W if s==0 else B;o=B|W;m=[];x=u
 while x:
  b=x&-x;x^=b;q=b.bit_length()-1;k=K&b
  w(q,k,(0,1,2,3)if k else((0,1)if s==0 else(2,3)),o^b,e,0,(q,),m,s)
 if m:return m
 x=u
 while x:
  b=x&-x;x^=b;q=b.bit_length()-1;k=K&b
  for d in((0,1,2,3)if k else((0,1)if s==0 else(2,3))):
   t=S[q*4+d]
   if t>=0 and not o>>t&1:m.append(((q,t),0))
 return m
def d(B,W,K,s,v):
 a,c=v;f,t=a[0],a[-1]
 if s==0:u,e=B,W
 else:u,e=W,B
 e&=~c;K&=~c;u&=~(1<<f);u|=1<<t;k=K>>f&1;K&=~(1<<f)
 if k or(t>27 if s==0 else t<4):K|=1<<t
 return(u,e,K)if s==0 else(e,u,K)
class Z(Exception):pass
N=[0];L=[0];T={};H=[0]*2048;R=[0]*256
def C(K,c):
 v=0;m=c
 while m:
  b=m&-m;m^=b;v+=130 if K&b else 100
 return v
def o(m,B,W,K,s,p,t):
 z=[]
 for v in m:
  a,c=v;q=0
  if t and a[0]==t[0]and a[-1]==t[1]and c==t[2]:q+=100000
  if c:q+=1000+C(K,c)
  y=a[-1]
  if not K>>a[0]&1 and(y>27 if s==0 else y<4):q+=500
  if R[p*2]==v:q+=400
  elif R[p*2+1]==v:q+=300
  q+=H[s*1024+a[0]+a[-1]*32]//16
  z.append((-q,len(z),v))
 z.sort()
 return[v for _,_,v in z]
def f(B,W,K,s,D,a,b,p,q,y):
 N[0]+=1
 if L[0]and N[0]>L[0]:raise Z
 if q>=40 or y+p>=400:return 0
 m=g(B,W,K,s)
 if not m:return-100000+p
 c=m[0][1]!=0
 if p>=128 or(D<=0 and not c):
  e=V(B,W,K);return e if s==0 else-e
 if D<0:D=0
 k=(B,W,K,s,q);e=T.get(k);t=None
 if e:
  if e[0]>=D:
   z,F,v=e[1],e[2],e[3]
   if z>99800:z-=p
   elif z<-99800:z+=p
   if F==0:return z
   if F==1 and z>=b:return z
   if F==2 and z<=a:return z
  t=e[3]
 n=o(m,B,W,K,s,p,t);a0=a;h=-100001;u=n[0]
 for v in n:
  B2,W2,K2=d(B,W,K,s,v)
  z=-f(B2,W2,K2,1-s,D-1,-b,-a,p+1,0 if v[1]else q+1,y)
  if z>h:h=z;u=v
  if z>a:a=z
  if a>=b:
   if not v[1]:
    y2=v[0][-1];k2=K>>v[0][0]&1
    if not(k2 or(y2>27 if s==0 else y2<4)):
     if R[p*2]!=v:R[p*2+1]=R[p*2];R[p*2]=v
     H[s*1024+v[0][0]+v[0][-1]*32]+=D*D+1
   break
 T[k]=(D,h+p if h>99800 else h-p if h<-99800 else h,2 if h<=a0 else 1 if h>=b else 0,(u[0][0],u[0][-1],u[1]))
 return h
def r(B,W,K,s,q,y):
 m=g(B,W,K,s)
 if len(m)==1:return m[0]
 o1=list(m);b=m[0];N[0]=0
 for D in range(1,41):
  L[0]=0 if D==1 else 8000
  a=-100100;z=[]
  try:
   for v in o1:
    B2,W2,K2=d(B,W,K,s,v)
    x=-f(B2,W2,K2,1-s,D-1,-100100,-a,1,0 if v[1]else q+1,y)
    z.append((-x,len(z),v))
    if x>a:a=x
  except Z:break
  z.sort();o1=[v for _,_,v in z];b=o1[0]
  if z[0][0]<=-99800:break
 return b
def P(p,b):
 q=u.Request(E+p,data=j.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return j.load(r)
 except u.HTTPError as e:raise SystemExit(e.code)
def n(s):
 f=s.split();B=W=K=0
 for i,c in enumerate(f[0]):
  if c=='b':B|=1<<i
  elif c=='B':B|=1<<i;K|=1<<i
  elif c=='w':W|=1<<i
  elif c=='W':W|=1<<i;K|=1<<i
 return B,W,K,0 if f[1]=='b' else 1,int(f[2])
while 1:
 Y=P("/game",{})
 if Y["status"]=="done":break
 T={}
 while Y["status"]=="your_move":
  B,W,K,s,q=n(Y["position"])
  Y=P("/move",{"game":Y["game"],"move":"".join("abcdefgh"[(x&3)*2+(x>>2&1)]+str((x>>2)+1) for x in r(B,W,K,s,q,Y["plies"])[0])})
