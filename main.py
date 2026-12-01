import json,os,sys,urllib.request as u,urllib.error as e
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
def post(p,b):
 r=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except e.HTTPError as h:return {"_c":h.code}
S=[-1]*128;J=[-1]*128
for s in range(32):
 r=s//4;f=(s%4)*2+r%2
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[s*4+d]=x*4+y//2
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:J[s*4+d]=x*4+y//2
A=[0,0,2,4,7,11,16,0];M=[0]*32;G=[0]*32
for s in range(32):
 r=s//4;f=(s%4)*2+r%2;v=A[r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f in(0,7):v-=1
 if r==0:v+=8 if f in(2,6) else 4 if f==4 else 0
 M[s]=v;G[s]=3*(min(f,7-f)+min(r,7-r))-6
N=0;BUD=22000;KL={}
class T(Exception):pass
def gen(B,W,K,s):
 us=B if s==0 else W;th=W if s==0 else B;oc=B|W;mv=[]
 def jp(q,k,o,t,c,p):
  an=0
  for d in((0,1,2,3) if k else((0,1) if s==0 else(2,3))):
   l=J[q*4+d]
   if l<0 or o>>l&1:continue
   m=S[q*4+d]
   if not t>>m&1:continue
   an=1
   if not k and((s==0 and l>=28)or(s==1 and l<4)):mv.append((p+(l,),c|1<<m))
   else:jp(l,k,o&~(1<<m),t&~(1<<m),c|1<<m,p+(l,))
  if not an and c:mv.append((p,c))
 z=us
 while z:
  y=z&-z;q=y.bit_length()-1;z^=y;jp(q,K>>q&1,oc&~(1<<q),th,0,(q,))
 if mv:return mv,1
 z=us
 while z:
  y=z&-z;q=y.bit_length()-1;z^=y;k=K>>q&1
  for d in((0,1,2,3) if k else((0,1) if s==0 else(2,3))):
   t=S[q*4+d]
   if t>=0 and not oc>>t&1:mv.append(((q,t),0))
 return mv,0
def ap(B,W,K,s,m):
 pa,cp=m;o=pa[0];t=pa[-1];k=K>>o&1;w=not k and((s==0 and t>=28)or(s==1 and t<4))
 if s==0:X=(B&~(1<<o))|1<<t;Y=W&~cp
 else:Y=(W&~(1<<o))|1<<t;X=B&~cp
 Z=(K&~(1<<o))&~cp
 if k or w:Z|=1<<t
 return X,Y,Z
def ev(B,W,K,s):
 a=0;p=0;u=0;o=B|W;z=B
 while z:
  y=z&-z;q=y.bit_length()-1;z^=y
  if K>>q&1:a+=130;p+=G[q]
  else:a+=100;p+=M[q]
  for d in((0,1,2,3)if K>>q&1 else(0,1)):
   t=S[q*4+d];u+=t>=0 and not o>>t&1
 z=W
 while z:
  y=z&-z;q=y.bit_length()-1;z^=y
  if K>>q&1:a-=130;p-=G[31-q]
  else:a-=100;p-=M[31-q]
  for d in((0,1,2,3)if K>>q&1 else(2,3)):
   t=S[q*4+d];u-=t>=0 and not o>>t&1
 n=(B|W).bit_count();v=a+p+a*(24-n)//96+u*3
 return v if s==0 else -v
def f(B,W,K,s,d,a,b,q,l,p):
 global N;N+=1
 if N>BUD:raise T
 if q>=40 or l<=0:return 0
 mv,c=gen(B,W,K,s)
 if not mv:return -100000+p
 if d<=0 and not c:return ev(B,W,K,s)
 if c:mv.sort(key=lambda x:-x[1].bit_count())
 k=KL.get(p)
 if k in mv:mv.remove(k);mv.insert(0,k)
 be=-10**9
 for m in mv:
  X,Y,Z=ap(B,W,K,s,m)
  v=-f(X,Y,Z,1-s,d-1,-b,-a,0 if m[1] else q+1,l-1,p+1)
  if v>be:be=v
  if be>a:a=be
  if a>=b:
   if not m[1]:KL[p]=m
   break
 return be
def root(B,W,K,s,q,l):
 global N;mv,c=gen(B,W,K,s)
 if len(mv)==1:return mv[0]
 N=0;bm=mv[0];be=-10**9
 for d in(1,2,4,6,8,10):
  try:
   b=-10**9;m2=bm;al=-10**9
   for m in[bm]+[x for x in mv if x!=bm]:
    X,Y,Z=ap(B,W,K,s,m)
    v=-f(X,Y,Z,1-s,d-1,-10**9,-al,0 if m[1] else q+1,l-1,1)
    if v>b:b,m2=v,m
    if b>al:al=b
   be,bm=b,m2
   if be>99900:break
  except T:break
 return bm
def sq(n):return(int(n[1])-1)*4+(ord(n[0])-97)//2
def nm(q):return chr(97+(q%4)*2+(q//4)%2)+str(q//4+1)
def choose(g):
 p=g["position"].split();t=p[0];s=0 if p[1]=="b" else 1;B=W=K=0
 for i,ch in enumerate(t):
  if ch=="b":B|=1<<i
  elif ch=="B":B|=1<<i;K|=1<<i
  elif ch=="w":W|=1<<i
  elif ch=="W":W|=1<<i;K|=1<<i
 m=root(B,W,K,s,int(p[2]),400-g["plies"])
 v="".join(nm(q) for q in m[0])
 return v if v in g["legal_moves"] else g["legal_moves"][0]
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  tr=set();mv=choose(g)
  while True:
   h=post("/move",{"game":g["game"],"move":mv})
   if h.get("_c")!=400:break
   tr.add(mv);mv=next((x for x in g["legal_moves"] if x not in tr),None)
   if mv is None:break
  if mv is None:h=post("/resign",{"game":g["game"]})
  g=h
 print(f"game {g.get('game')}: {g.get('outcome')} by {g.get('reason')}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
