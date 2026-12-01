import json,os,sys
from urllib.request import Request,urlopen
E=os.environ.get('MAKEFUN_ENV_URL')or sys.exit('no env')
F='abcdefgh'
M={'b':1,'B':2,'w':3,'W':4}
def post(p,b):
 r=Request(E+p,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 try:
  with urlopen(r)as x:return json.load(x)
 except Exception as e:sys.exit(str(e))
def sq(n):return(int(n[1])-1)*4+((ord(n[0])-97)>>1)
def nm(i):
 r=i//4;return F[(i%4)*2+r%2]+str(r+1)
N=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;t=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  a=r+dr;u=f+df
  s=a*4+(u>>1)if 0<=a<8 and 0<=u<8 and not(a+u)%2 else -1
  a=r+2*dr;u=f+2*df
  j=a*4+(u>>1)if 0<=a<8 and 0<=u<8 and not(a+u)%2 else -1
  t.append((s,j))
 N.append(tuple(t))
PM=tuple((i//4)*5+min((i%4)*2+(i//4)%2,7-((i%4)*2+(i//4)%2))+(4 if i//4==0 else 0)for i in range(32))
PK=tuple(3*(min((i%4)*2+(i//4)%2,7-((i%4)*2+(i//4)%2))+min(i//4,7-i//4))for i in range(32))
V=[[0]*32 for _ in range(5)]
for i in range(32):V[1][i]=100+PM[i];V[2][i]=300+PK[i];V[3][31-i]=-100-PM[i];V[4][31-i]=-300-PK[i]
def jp(b,i,s,ds,pa,out):
 a=0
 for d in ds:
  m,l=N[i][d]
  if m>=0 and b[m] and(b[m]-1)//2!=s and l>=0 and not b[l]:
   a=1;c=b[m];p=b[i];b[m]=0;b[i]=0;b[l]=p
   if p%2 and(s==0 and l>27 or s==1 and l<4):out.append(tuple(pa+[l]))
   else:jp(b,l,s,ds,pa+[l],out)
   b[m]=c;b[i]=p;b[l]=0
 if not a and len(pa)>1:out.append(tuple(pa))
def gen(b,s,x=0):
 c=[];q=[]
 for i,p in enumerate(b):
  if p and(p-1)//2==s:
   ds=(0,1,2,3)if p%2==0 else((0,1)if s==0 else(2,3))
   jp(b,i,s,ds,[i],c)
   for d in ds*(not x):
    l=N[i][d][0]
    if l>=0 and not b[l]:q.append((i,l))
 return c or q
def do(b,m,s):
 p=b[m[0]];b[m[0]]=0;c=[]
 for a,z in zip(m,m[1:]):
  if abs(z//4-a//4)==2:
   for d in range(4):
    if N[a][d][1]==z:x=N[a][d][0];break
   if b[x]:c.append((x,b[x]));b[x]=0
 b[m[-1]]=p;w=0
 if p%2 and(s==0 and m[-1]>27 or s==1 and m[-1]<4):b[m[-1]]=p+1;w=1
 return c,w
def un(b,m,c,w):
 p=b[m[-1]]
 if w:p-=1
 b[m[-1]]=0;b[m[0]]=p
 for x,v in c:b[x]=v
def ev(b,s):
 v=0;n=0
 for i,p in enumerate(b):
  if p:v+=V[p][i];n+=1
 if n<13:v+=v*(13-n)//32
 return v if s==0 else -v
TT={}
KL=[[0,0]for _ in range(16)]
H=[[0]*32 for _ in range(32)]
NC=[0]
CAP=45000
class A(Exception):pass
def qs(b,s,a,be):
 NC[0]+=1
 if NC[0]>CAP:raise A
 v=ev(b,s)
 if v>=be:return be
 if v>a:a=v
 ms=gen(b,s,1)
 if ms and abs(ms[0][1]//4-ms[0][0]//4)==2:
  ms.sort(key=lambda m:-len(m))
  for m in ms:
   c,w=do(b,m,s)
   v=-qs(b,1-s,-be,-a)
   un(b,m,c,w)
   if v>=be:return be
   if v>a:a=v
 return a
def sr(b,s,d,a,be,p):
 NC[0]+=1
 if NC[0]>CAP:raise A
 if d<=0:return qs(b,s,a,be)
 ms=gen(b,s)
 if not ms:return-10000-d
 k=(bytes(b),s);e=TT.get(k);o=a
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:
   if e[1]>=be:return e[1]
   a=max(a,e[1])
  elif e[1]<=a:return e[1]
  else:be=min(be,e[1])
 ms.sort(key=lambda m:(0 if e and m==e[3] else 1 if m in KL[p] else 2,-len(m),-H[m[0]][m[1]]))
 bt=None
 for m in ms:
  c,w=do(b,m,s)
  v=-sr(b,1-s,d-1,-be,-a,p+1)
  un(b,m,c,w)
  if v>=be:
   if len(m)==2 and abs(m[1]//4-m[0]//4)==1:KL[p][1]=KL[p][0];KL[p][0]=m;H[m[0]][m[1]]+=d*d
   TT[k]=(d,v,1,m);return be
  if v>a:a=v;bt=m
 TT[k]=(d,a,2 if a<=o else 0,bt or(e[3] if e else 0))
 return a
def choose(b,s,ms):
 if len(ms)==1:return ms[0]
 global CAP;CAP=70000-2000*sum(p>0 for p in b)
 NC[0]=0;best=ms[0];ob=bytes(b)
 ms=sorted(ms,key=lambda m:-len(m))
 for d in range(1,13):
  try:
   a=-10**9;bt=best
   ms.sort(key=lambda m:0 if m==best else 1)
   for m in ms:
    c,w=do(b,m,s)
    v=-sr(b,1-s,d-1,-10**9,-a,1)
    un(b,m,c,w)
    if v>a:a=v;bt=m
   best=bt
  except A:b[:]=ob;break
 return best
while True:
 g=post('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  b=bytearray(32)
  for i,ch in enumerate(g['position'].split()[0]):b[i]=M.get(ch,0)
  s=0 if g['colour']=='black' else 1
  ms=[tuple(sq(x[i:i+2])for i in range(0,len(x),2))for x in g['legal_moves']]
  try:mv=choose(b,s,ms)
  except Exception:mv=max(ms,key=len)
  g=post('/move',{'game':g['game'],'move':''.join(nm(i)for i in mv)})
