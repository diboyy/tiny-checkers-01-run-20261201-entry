import json,os,sys,urllib.request,urllib.error
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
R=[];C=[];N=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;R.append(r);C.append(f);N.append(F[f]+str(r+1))
def sq(s):
 f=ord(s[0])-97;r=int(s[1])-1;return r*4+(f//2 if r%2==0 else (f-1)//2)
def idx(r,f):
 return -1 if r<0 or r>7 or f<0 or f>7 or (r+f)%2 else r*4+(f//2 if r%2==0 else (f-1)//2)
def post(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(p+": HTTP "+str(e.code))
def parse(pos):
 t=pos.split();m={'.':0,'b':1,'B':2,'w':3,'W':4};return [m[c] for c in t[0]],1 if t[1]=='b' else -1
def jumps(b,s,p,path,caps,out):
 f=False;man=p in(1,3);dirs=[(1,-1),(1,1)] if p==1 else [(-1,-1),(-1,1)] if p==3 else [(1,-1),(1,1),(-1,-1),(-1,1)]
 for dr,df in dirs:
  m=idx(R[path[-1]]+dr,C[path[-1]]+df)
  l=idx(R[path[-1]]+2*dr,C[path[-1]]+2*df)
  if m>=0 and l>=0 and b[l]==0 and ((s>0 and b[m] in(3,4)) or (s<0 and b[m] in(1,2))):
   f=True;old=b[m];b[m]=0;b[path[-1]]=0;b[l]=p
   if man and ((s>0 and R[l]==7) or (s<0 and R[l]==0)):
    out.append((tuple(path+[l]),tuple(caps+[m])))
   else:jumps(b,s,p,path+[l],caps+[m],out)
   b[l]=0;b[path[-1]]=p;b[m]=old
 if not f and len(path)>1:out.append((tuple(path),tuple(caps)))
def gen(b,s):
 own=(1,2) if s>0 else (3,4);caps=[]
 for i,p in enumerate(b):
  if p in own:jumps(b,s,p,[i],[],caps)
 if caps:return caps
 out=[]
 for i,p in enumerate(b):
  if p in own:
   dirs=[(1,-1),(1,1)] if p==1 else [(-1,-1),(-1,1)] if p==3 else [(1,-1),(1,1),(-1,-1),(-1,1)]
   for dr,df in dirs:
    l=idx(R[i]+dr,C[i]+df)
    if l>=0 and b[l]==0:out.append(((i,l),()))
 return out
def apply(b,path,caps):
 n=b[:];p=n[path[0]];n[path[0]]=0
 for c in caps:n[c]=0
 if p==1 and R[path[-1]]==7:p=2
 if p==3 and R[path[-1]]==0:p=4
 n[path[-1]]=p;return n
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+R[i]*6+(4 if 2<=C[i]<=5 else 0)
  elif p==3:s-=100+(7-R[i])*6+(4 if 2<=C[i]<=5 else 0)
  elif p==2:s+=170+3*(3-abs(C[i]-3))+(7-R[i])*2
  elif p==4:s-=170+3*(3-abs(C[i]-3))+R[i]*2
 return s
TT={};ND=[0];LIM=10000
class A(Exception):pass
def search(b,s,d,a,be):
 ND[0]+=1
 if ND[0]>LIM:raise A
 if d<=0:
  caps=[m for m in gen(b,s) if m[1]]
  if not caps:return ev(b)*s
  v=-99999
  for path,caps2 in caps:
   v=max(v,-search(apply(b,path,caps2),-s,0,-be,-a))
   a=max(a,v)
   if a>=be:break
  return v
 k=(bytes(b),s,d)
 if k in TT:
  e=TT[k]
  if e[0]>=d:return e[1]
 ms=gen(b,s)
 if not ms:return -10000-d
 ms.sort(key=lambda m:(-len(m[1]),-(R[m[0][-1]]==7 or R[m[0][-1]]==0)))
 v=-99999
 for path,caps in ms:
  v=max(v,-search(apply(b,path,caps),-s,d-1,-be,-a));a=max(a,v)
  if a>=be:break
 TT[k]=(d,v);return v
def best(b,s,legal):
 if len(legal)==1:return legal[0]
 moves=[]
 for mv in legal:
  path=tuple(sq(mv[i:i+2]) for i in range(0,len(mv),2));moves.append((mv,path))
 ND[0]=0;TT.clear();bm=moves[0][0];bv=-99999
 for dep in(2,4,6,8,10):
  ND[0]=0
  try:
   cur=None;cv=-99999
   for mv,path in moves:
    caps=[]
    for j in range(len(path)-1):
     r1,c1=R[path[j]],C[path[j]];r2,c2=R[path[j+1]],C[path[j+1]]
     if abs(r2-r1)==2:caps.append(idx((r1+r2)//2,(c1+c2)//2))
    v=-search(apply(b,path,tuple(caps)),-s,dep-1,-99999,99999)
    if v>cv:cv=v;cur=mv
   bm,bv=cur,cv
  except A:break
 return bm
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,s=parse(g["position"]);g=post("/move",{"game":g["game"],"move":best(b,s,g["legal_moves"])})
 print("game",g["game"],g.get("outcome"),g.get("reason"),file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
