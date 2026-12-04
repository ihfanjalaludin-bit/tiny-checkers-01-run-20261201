import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit()
def P(p,b):
 try:
  q=u.Request(E+p,data=json.dumps(b).encode());return json.load(u.urlopen(q))
 except:sys.exit(1)
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 for d in range(4):
  a=1 if d<2 else -1;b=1 if d%2==0 else -1;x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[s][d]=x*4+(y>>1)
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:J[s][d]=x*4+(y>>1)
A=tuple(100+(s>>2)*4+(3-abs((s&3)-1))for s in range(32))
H=tuple(175+3*(6-abs((s>>2)-3)-abs((s&3)-1))for s in range(32))
N=[0];L=20000;D={};K={}
def Y(m,n,o,p,w,h,c):
 s,e=h[0],h[-1]
 if w==0:
  o&=~c;p&=~c;k=(n>>s)&1;m&=~(1<<s);n&=~(1<<s)
  if k or e>=28:n|=1<<e
  else:m|=1<<e
 else:
  m&=~c;n&=~c;k=(p>>s)&1;o&=~(1<<s);p&=~(1<<s)
  if k or e<4:p|=1<<e
  else:o|=1<<e
 return m,n,o,p
def U(m,n,o,p,w,s,h,c,t):
 v=m|n|o|p;e=(o|p) if w==0 else (m|n);k=((n if w==0 else p)>>s)&1;d=range(4) if k else ((0,1) if w==0 else (2,3));a=0
 for q in d:
  x,y=S[s][q],J[s][q]
  if x>=0 and y>=0 and (e>>x)&1 and not(v>>y)&1:
   a=1;z=c|(1<<x)
   if w==0:
    g,b=m&~(1<<s),n&~(1<<s);o2=o&~(1<<x);p2=p&~(1<<x)
    if k or y>=28:b|=1<<y
    else:g|=1<<y
   else:
    g,b=m&~(1<<x),n&~(1<<x);o2=o&~(1<<s);p2=p&~(1<<s)
    if k or y<4:p2|=1<<y
    else:o2|=1<<y
   if not k and (y>=28 if w==0 else y<4):t.append((h+(y,),z,(g,b,o2,p2)))
   else:U(g,b,o2,p2,w,y,h+(y,),z,t)
 if not a and len(h)>1:t.append((h,c,(m,n,o,p)))
def G(m,n,o,p,w):
 t=[];q=(m|n) if w==0 else (o|p)
 while q:
  l=q&-q;s=l.bit_length()-1;q^=l;U(m,n,o,p,w,s,(s,),0,t)
 if t:return t
 v=m|n|o|p
 for q,dd in (((m if w==0 else o),((0,1) if w==0 else (2,3))),((n if w==0 else p),range(4))):
  while q:
   l=q&-q;s=l.bit_length()-1;q^=l
   for d in dd:
    z=S[s][d]
    if z>=0 and not(v>>z)&1:t.append(((s,z),0,Y(m,n,o,p,w,(s,z),0)))
 return t
def V(m,n,o,p):
 v=0
 for b,t,g in ((m,A,1),(n,H,1),(o,A,-1),(p,H,-1)):
  while b:
   l=b&-b;v+=g*t[(l.bit_length()-1)^(28 if g<0 else 0)];b^=l
 return v
def Q(m,n,o,p,w,a,b):
 N[0]+=1
 if N[0]>L:raise TimeoutError
 s=V(m,n,o,p)*(1 if w==0 else -1)
 if s>=b:return b
 if s>a:a=s
 z=[q for q in G(m,n,o,p,w) if q[1] or (q[0][-1]>=28 if w==0 else q[0][-1]<4)]
 if not z:return a
 z.sort(key=lambda q:-q[1].bit_count())
 for _,_,(g,h,i,j) in z:
  s=-Q(g,h,i,j,w^1,-b,-a)
  if s>=b:return b
  if s>a:a=s
 return a
def T(m,n,o,p,w,d,a,b,y):
 N[0]+=1
 if N[0]>L:raise TimeoutError
 q=(m,n,o,p,w);e=D.get(q)
 if e and e[0]>=d:
  v,f=e[1],e[2]
  if f==0:return v
  if f==1 and v>=b:return b
  if f==2 and v<=a:return a
 if d<=0:return Q(m,n,o,p,w,a,b)
 z=G(m,n,o,p,w)
 if not z:return -100000-d
 r=e[3] if e else None;k=K.get(y)
 z.sort(key=lambda x:(0,0) if x[0]==r else (1,-x[1].bit_count()) if x[1] else (2,0) if x[0]==k else (3,0))
 a0=a;v=-10**9;u=None
 for h,cp,(g,i,j,cc) in z:
  s=-T(g,i,j,cc,w^1,d-1,-b,-a,y+1)
  if s>v:v,u=s,h
  if s>a:a=s
  if a>=b:
   if not cp:K[y]=h
   break
 if v<=a0:f=2
 elif v>=b:f=1
 else:f=0
 if len(D)>200000:D.clear()
 D[q]=(d,v,f,u)
 return v
def R(pos):
 m=n=o=p=0
 for i,ch in enumerate(pos.split()[0]):
  if ch=="b":m|=1<<i
  elif ch=="B":n|=1<<i
  elif ch=="w":o|=1<<i
  elif ch=="W":p|=1<<i
 return m,n,o,p,0 if pos.split()[1]=="b" else 1
def M(h):
 s=""
 for q in h:
  r=q>>2;s+="abcdefgh"[(q&3)*2+(r&1)]+str(r+1)
 return s
def C(pos,legal):
 m,n,o,p,w=R(pos);z=G(m,n,o,p,w)
 if not z:return legal[0]
 if len(z)==1:return M(z[0][0])
 u=None
 for d in range(1,13):
  N[0]=0
  try:
   v=-10**9;a=-10**9;c=None
   for h,_,(g,i,j,cc) in sorted(z,key=lambda x:0 if x[0]==u else 1):
    s=-T(g,i,j,cc,w^1,d-1,-10**9,-a,1)
    if s>v:v,c=s,h
    if s>a:a=s
   u=c
  except TimeoutError:break
 t=M(u)
 return t if t in legal else legal[0]
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=P("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"])})
