import json,os,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 with urllib.request.urlopen(U+p,json.dumps(b).encode()) as x:return json.load(x)
F="abcdefgh"
MID={};NB=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;l=[]
 for dr in(-1,1):
  for df in(-1,1):
   a=r+dr;c=f+df
   if 0<=a<8 and 0<=c<8:
    j=a*4+c//2
    d=r+2*dr;e=f+2*df
    k=d*4+e//2 if 0<=d<8 and 0<=e<8 else -1
    l.append((j,k,dr))
    if k>=0:MID[i*32+k]=j
 NB.append(l)
VM=[int(c,36)for c in"06361110266658847bbbcffbghhh0000"]
VK=[int(c,36)for c in"0462486248a68ca66ac86a8426842640"]
TT={};KH={};HS={}
NN=[0];LM=[27000]
class AB(Exception):pass
V={'b':100,'B':130,'w':-100,'W':-130}
def ev(b,s):
 m=0;p=0;c=0
 for i,x in enumerate(b):
  if x!='.':
   c+=1;m+=V[x];j=i if x in'bB' else 31-i;p+=(VM[j] if x in'bw' else VK[j])*(1 if x in'bB' else -1)
 if m:m+=m*(24-c)//80
 e=m+p
 return e if s=='b' else -e
def gen(b,s):
 me='bB' if s=='b' else 'wW';fo='wW' if s=='b' else 'bB'
 fw=1 if s=='b' else -1;fr=7 if s=='b' else 0;cp=[]
 def jp(i,pth,tk):
  ex=False
  for j,k,dr in NB[i]:
   if k>=0 and b[j] in fo and b[k]=='.' and (b[i]<'a' or dr==fw):
    ex=True;q=b[i];b[i]='.';b[k]=q;t=b[j];b[j]='.'
    if q>='a' and k//4==fr:cp.append(pth+(k,))
    else:jp(k,pth+(k,),tk+1)
    b[j]=t;b[k]='.';b[i]=q
  if not ex and tk:cp.append(pth)
 for i,x in enumerate(b):
  if x in me:jp(i,(i,),0)
 if cp:return cp
 qm=[]
 for i,x in enumerate(b):
  if x in me:
   for j,k,dr in NB[i]:
    if b[j]=='.' and (x<'a' or dr==fw):qm.append((i,j))
 return qm
def appl(b,m):
 q=b[m[0]];b[m[0]]='.';cap=[]
 for a,z in zip(m,m[1:]):
  if abs(z//4-a//4)==2:
   j=MID[a*32+z];cap.append((j,b[j]));b[j]='.'
 b[m[-1]]=q.upper() if(q=='b'and m[-1]>27)or(q=='w'and m[-1]<4)else q
 return q,cap
def undo(b,m,q,cap):
 b[m[0]]=q;b[m[-1]]='.'
 for j,x in cap:b[j]=x
def O(s):return 'w' if s=='b' else 'b'
def qs(b,s,a,be,pl):
 NN[0]+=1
 if NN[0]>LM[0]:raise AB
 st=ev(b,s)
 if st>=be:return be
 if st>a:a=st
 o=O(s)
 ms=gen(b,s)
 if not ms:return -10000+pl
 for m in ms:
  if abs(m[1]//4-m[0]//4)!=2:continue
  q,cap=appl(b,m)
  v=-qs(b,o,-be,-a,pl+1)
  undo(b,m,q,cap)
  if v>=be:return be
  if v>a:a=v
 return a
def sr(b,s,d,a,be,pl):
 NN[0]+=1
 if NN[0]>LM[0]:raise AB
 if d==0:return qs(b,s,a,be,pl)
 key=(tuple(b),s);e=TT.get(key);bm=None
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
  bm=e[3]
 ms=gen(b,s)
 if not ms:return -10000+pl
 o=O(s);a0=a;bv=-10**9;bb=None
 for m in om(b,s,ms,d,bm):
  q,cap=appl(b,m)
  v=-sr(b,o,d-1,-be,-a,pl+1)
  undo(b,m,q,cap)
  if v>bv:bv=v;bb=m
  if v>a:a=v
  if a>=be:
   if len(m)==2:
    KH.setdefault(d,[]);k=KH[d]
    if m not in k:k.insert(0,m);del k[2:]
    HS[m]=HS.get(m,0)+d*d
   break
 TT[key]=(d,bv,0 if a0<bv<be else 1 if bv>=be else 2,bb)
 return bv
def om(b,s,ms,d,bm):
 if len(ms)<2:return ms
 kl=KH.get(d,());fw=7 if s=='b' else 0
 def sc(m):
  v=HS.get(m,0)
  if m==bm:v+=100000
  if m in kl:v+=5000
  if abs(m[1]//4-m[0]//4)==2:
   for a,z in zip(m,m[1:]):
    x=b[MID[a*32+z]];v+=1000+abs(V[x])
  if b[m[0]]>='a' and m[-1]//4==fw:v+=400
  return -v
 return sorted(ms,key=sc)
def think(b,s):
 ms=gen(b,s)
 if len(ms)==1:return ms[0]
 pc=sum(x!='.' for x in b)
 LM[0]=25000 if pc>=20 else 35000 if pc>=12 else 42000
 NN[0]=0;TT.clear();KH.clear();HS.clear()
 bm=ms[0];o=O(s)
 for d in range(1,15):
  try:
   a=-10**9;bv=-10**9;cur=None
   for m in om(b,s,ms,d,None):
    q,cap=appl(b,m)
    v=-sr(b,o,d-1,-10**9,-a,1)
    undo(b,m,q,cap)
    if v>bv:bv=v;cur=m
    if v>a:a=v
   bm=cur
  except AB:break
 return bm
def choose(pos,legal):
 f=pos.split();b=list(f[0]);s=f[1]
 m=think(b,s);t=''.join(F[(i%4)*2+(i//4)%2]+str(i//4+1) for i in m)
 if t in legal:return t
 return legal[0]
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
