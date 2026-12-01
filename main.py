import os,json
from urllib.request import urlopen,Request
X=Exception
W=[chr(97+((i&3)*2+((i>>2)&1)))+str(i//4+1) for i in range(32)]
S=[];J=[];A=[];C=[]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1);s=[];j=[]
 for d in range(4):
  u=1 if d>1 else -1;v=1 if d&1 else -1
  s.append((r+u)*4+((f+v)>>1) if 0<=r+u<8 and 0<=f+v<8 else -1)
  j.append((r+2*u)*4+((f+2*v)>>1) if 0<=r+2*u<8 and 0<=f+2*v<8 else -1)
 S.append(tuple(s));J.append(tuple(j))
 A.append(100+5*r+(2 if 1<f<6 else 0)+(4 if r==0 else 0))
 C.append(175+6-(abs(2*r-7)+abs(2*f-7))//2)
V=[-C[i^28] for i in range(32)]+[-A[i^28] for i in range(32)]+[0]*32+A+C
DS=[(0,1,2,3),(0,1),0,(2,3),(0,1,2,3)]
T={};H=[0]*1024;K=[[0,0] for _ in range(64)]
ND=0;BG=40000
def ev(B,s,nc):
 t=n=0;z=V
 for i,p in enumerate(B):
  if p:n+=1;t+=z[(p+2)*32+i]
 t=t*(56-n)//32
 if nc>25:t=t*(40-nc)//15
 return t if s>0 else -t
def jc(B,s,i,p,ma,pa,ta,o):
 f=0
 for d in DS[p+2]:
  m=S[i][d];e=J[i][d]
  if m>=0 and e>=0 and B[m] and (B[m]>0)!=(s>0) and not B[e]:
   f=1;q=B[m];B[m]=0;B[i]=0
   c=ma and ((s>0 and e>27) or (s<0 and e<4))
   w=2*s if c else p
   B[e]=w
   if c:o.append((pa+(e,),ta+(m,)))
   else:jc(B,s,e,w,ma,pa+(e,),ta+(m,),o)
   B[e]=0;B[m]=q;B[i]=p
 if not f and ta:o.append((pa,ta))
def gen(B,s):
 c=[];q=[]
 for i,p in enumerate(B):
  if p and (p>0)==(s>0):
   jc(B,s,i,p,abs(p)==1,(i,),(),c)
   if not c:
    for d in DS[p+2]:
     e=S[i][d]
     if e>=0 and not B[e]:q.append(((i,e),()))
 return c if c else q
def mk(B,m,s):
 p=B[m[0][0]];e=m[0][-1];c=[]
 for x in m[1]:c.append(B[x]);B[x]=0
 B[m[0][0]]=0;n=p
 if abs(p)==1 and ((s>0 and e>27) or (s<0 and e<4)):n=2*s
 B[e]=n
 return(p,c,n)
def un(B,m,u):
 p,c,n=u;e=m[0][-1];B[e]=0
 for x,v in zip(m[1],c):B[x]=v
 B[m[0][0]]=p
def qs(B,a,b,s,pl,nc):
 global ND
 ND+=1
 if ND>BG:raise X
 v=ev(B,s,nc)
 if v>=b:return b
 if v>a:a=v
 c=gen(B,s)
 if not c:return -99999+pl
 if not c[0][1]:return a
 c.sort(key=lambda m:sum(3 if abs(B[x])==2 else 1 for x in m[1]),reverse=True)
 for m in c:
  u=mk(B,m,s);v=-qs(B,-b,-a,-s,pl+1,0);un(B,m,u)
  if v>a:a=v
  if a>=b:break
 return a
def sr(B,d,a,b,s,pl,nc):
 global ND
 ND+=1
 if ND>BG:raise X
 if d<=0:return qs(B,a,b,s,pl,nc)
 k=(tuple(B),s,nc);e=T.get(k);tm=None
 if e:
  if e[0]>=d:
   if e[1]==0:return e[2]
   if e[1]==1 and e[2]>a:a=e[2]
   if e[1]==2 and e[2]<b:b=e[2]
   if a>=b:return e[2]
  tm=e[3]
 ms=gen(B,s)
 if not ms:return -99999+pl
 A=a;be=-10**9;bm=ms[0]
 ms.sort(key=lambda m:10**7 if m==tm else 5000+100*len(m[1]) if m[1] else (3000 if m in K[pl] else H[m[0][0]*32+m[0][-1]]),reverse=True)
 for m in ms:
  u=mk(B,m,s);v=-sr(B,d-1,-b,-a,-s,pl+1,0 if m[1] else nc+1);un(B,m,u)
  if v>be:be=v;bm=m
  if v>a:a=v
  if a>=b:
   if not m[1]:
    if K[pl][0]!=m:K[pl][1]=K[pl][0];K[pl][0]=m
    H[m[0][0]*32+m[0][-1]]+=d*d
   break
 T[k]=(d,2 if be<=A else 1 if be>=b else 0,be,bm)
 return be
def think(B,s,nc,pl):
 global BG,ND
 n=sum(1 for p in B if p)
 BG=27000 if n>19 else 38000 if n>13 else 60000
 if pl>160:BG=BG*3//5
 elif pl>80:BG=BG*4//5
 if len(T)>200000:T.clear()
 ms=gen(B,s)
 if not ms:return None
 if len(ms)==1:return ms[0]
 O=B[:];ND=0;be=ms[0]
 for d in range(1,41):
  try:
   ms.sort(key=lambda m:10**7 if m==be else 5000+100*len(m[1]) if m[1] else H[m[0][0]*32+m[0][-1]],reverse=True)
   a=-10**9;nb=be
   for m in ms:
    u=mk(B,m,s);v=-sr(B,d-1,-10**9,-a,-s,1,0 if m[1] else nc+1);un(B,m,u)
    if v>a:a=v;nb=m
   be=nb
  except X:break
 B[:]=O
 return be
U=os.environ['MAKEFUN_ENV_URL']
def post(p,o):
 q=urlopen(Request(U+p,json.dumps(o).encode(),{'Content-Type':'application/json'}))
 return json.loads(q.read())
M={'.':0,'b':1,'B':2,'w':-1,'W':-2}
while 1:
 g=post('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  t=g['position'].split();B=[M[c] for c in t[0]];s=1 if t[1]=='b' else -1;nc=int(t[2])
  try:m=think(B,s,nc,g['plies'])
  except Exception:m=None
  mv=''.join(W[i] for i in m[0]) if m else g['legal_moves'][0]
  if mv not in g['legal_moves']:mv=g['legal_moves'][0]
  g=post('/move',{'game':g['game'],'move':mv})
