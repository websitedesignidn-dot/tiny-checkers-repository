import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
F=[];R=[];D=[];J=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;F.append(f);R.append(r);d=[];j=[]
 for a,b in ((1,1),(1,-1),(-1,1),(-1,-1)):
  x=f+a;y=r+b
  if 0<=x<8 and 0<=y<8:d.append((y*4+(x//2 if y%2==0 else (x-1)//2),b))
  x2=f+2*a;y2=r+2*b
  if 0<=x2<8 and 0<=y2<8:j.append(((r+b)*4+((f+a)//2 if (r+b)%2==0 else (f+a-1)//2),y2*4+(x2//2 if y2%2==0 else (x2-1)//2),b))
 D.append(d);J.append(j)
def P(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 return json.load(urllib.request.urlopen(q))
def A(b,m):
 n=b[:];p=n[m[0]]
 for x,y in zip(m,m[1:]):
  n[x]=0
  if abs(R[y]-R[x])==2:
   f=(F[x]+F[y])//2;r=(R[x]+R[y])//2;n[r*4+(f//2 if r%2==0 else (f-1)//2)]=0
  n[y]=p
 if abs(p)==1 and ((p>0 and R[m[-1]]==7) or (p<0 and R[m[-1]]==0)):n[m[-1]]=2 if p>0 else -2
 return n
def G(b,s):
 C=[];M=[]
 def c(z,w,h):
  k=abs(w[z])==2;e=0
  for o,d,dr in J[z]:
   if w[o]*s<0 and w[d]==0 and (k or dr==s):
    e=1;n=w[:];n[o]=0;n[z]=0;n[d]=w[z]
    if not k and ((s==1 and R[d]==7) or (s==-1 and R[d]==0)):n[d]=2*s;C.append(h+[d])
    else:c(d,n,h+[d])
  if not e and len(h)>1:C.append(h)
 for i,p in enumerate(b):
  if p*s<=0:continue
  k=abs(p)==2
  c(i,b[:],[i])
  for d,dr in D[i]:
   if b[d]==0 and (k or dr==s):M.append([i,d])
 return C if C else M
def V(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   v=100 if abs(p)==1 else 135
   if abs(p)==1:v+=R[i]*6 if p>0 else (7-R[i])*6
   else:v+=6-abs(F[i]-3)-abs(R[i]-3)
   t+=v if p>0 else -v
 return t*s
def S(b,s,d,a,e,q):
 m=G(b,s)
 if not m:return -9999+q
 z=abs(R[m[0][1]]-R[m[0][0]])==2
 if d<=0:
  if not z:return V(b,s)
  w=-99999
  for v in m:
   x=-S(A(b,v),-s,0,-e,-a,q+1)
   if x>w:w=x
   if w>a:a=w
   if a>=e:break
  return w
 m.sort(key=lambda v:(-len(v),R[v[-1]]==7 or R[v[-1]]==0))
 w=-99999
 for v in m:
  x=-S(A(b,v),-s,d-1,-e,-a,q+1)
  if x>w:w=x
  if w>a:a=w
  if a>=e:break
 return w
def Q(x):return int(x[1])-1<<2|((ord(x[0])-97)//2 if int(x[1])%2==1 else (ord(x[0])-98)//2)
def W(pos,legal):
 b=[0]*32
 for i,ch in enumerate(pos.split()[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(ch,0)
 s=1 if pos.split()[1]=='b' else -1
 if len(legal)==1:return legal[0]
 n=sum(1 for p in b if p);d=8 if n<=12 else 7 if n<=20 else 6
 w=-99999;bm=legal[0]
 for mv in legal:
  h=[Q(mv[i:i+2]) for i in range(0,len(mv),2)]
  x=-S(A(b,h),-s,d-1,-99999,99999,1)
  if x>w:w=x;bm=mv
 return bm
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=P("/move",{"game":g["game"],"move":W(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
