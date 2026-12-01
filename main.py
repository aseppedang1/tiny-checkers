import json as j,os,sys,urllib.request as u,urllib.error as e
Q=[((i%4)*2+(i//4)%2,i//4)for i in range(32)]
G={p:i for i,p in enumerate(Q)}
D=[(1,1),(-1,1),(1,-1),(-1,-1)]
N=[[((G.get((f+a,r+b)),G.get((f+2*a,r+2*b)))if G.get((f+a,r+b))is not None and G.get((f+2*a,r+2*b))is not None else None)for a,b in D]for f,r in Q]
P=[[G.get((f+a,r+b),-1)for a,b in D]for f,r in Q]
V=(0,100,200)
A=[0,2,4,6,8,10,12,30]
n=0
K=25000
U={}
H=100000
class C(Exception):pass
def E(b,s):
 t=0
 for i,v in enumerate(b):
  if v:
   a=abs(v);t+=V[a]if v>0 else-V[a]
   if a==1:
    t+=A[i//4]if v>0 else-A[7-i//4]
   f=Q[i][0]
   if 2<=f<=5:t+=2 if v>0 else-2
 return t*s
def J(b,s,i,p,o):
 v=b[i];k=abs(v)==2;f=7 if s>0 else 0;z=0
 for d in range(4):
  if not k and((s>0 and D[d][1]<0)or(s<0 and D[d][1]>0)):continue
  y=N[i][d]
  if not y:continue
  m,l=y
  if b[m]*s<0 and b[l]==0:
   z=1;c=b[m];b[m]=0;b[i]=0;b[l]=v
   if abs(v)==1 and Q[l][1]==f:b[l]=2*s;o.append(p+(l,))
   else:J(b,s,l,p+(l,),o)
   b[m]=c;b[i]=v;b[l]=0
 if not z and len(p)>1:o.append(p)
def M(b,s):
 c=[]
 for i,v in enumerate(b):
  if v*s>0:J(b,s,i,(i,),c)
 c=[x for x in c if len(x)>1]
 if c:return c
 m=[]
 for i,v in enumerate(b):
  if v*s>0:
   k=abs(v)==2
   for d in range(4):
    if not k and((s>0 and D[d][1]<0)or(s<0 and D[d][1]>0)):continue
    q=P[i][d]
    if q>=0 and b[q]==0:m.append((i,q))
 return m
def Y(b,p):
 d=b[:];v=d[p[0]];d[p[0]]=0
 for a,c in zip(p,p[1:]):
  f,r=Q[a];g,h=Q[c]
  if abs(h-r)==2:d[G[((f+g)//2,(r+h)//2)]]=0
 f=7 if v>0 else 0
 d[p[-1]]=2*(1 if v>0 else-1)if abs(v)==1 and Q[p[-1]][1]==f else v
 return d
def O(b,s,m,t):
 def k(x):
  w=0
  if x==t:w+=10000
  if abs(Q[x[1]][1]-Q[x[0]][1])==2:
   f,r=Q[x[0]];g,h=Q[x[1]];w+=1000+abs(b[G[((f+g)//2,(r+h)//2)]])*100
  return-w
 return sorted(m,key=k)
def Z(b,s,a,y,q):
 global n
 n+=1
 if n>K:raise C
 t=E(b,s)
 if t>=y:return y
 if t>a:a=t
 if q<=0:return a
 for m in O(b,s,[x for x in M(b,s)if abs(Q[x[1]][1]-Q[x[0]][1])==2],None):
  v=-Z(Y(b,m),-s,-y,-a,q-1)
  if v>=y:return y
  if v>a:a=v
 return a
def F(b,s,d,a,y,p):
 global n
 n+=1
 if n>K:raise C
 k=(tuple(b),s);t=U.get(k);g=t[3]if t and t[0]>=d else None
 if t and t[0]>=d:
  if t[2]==0:return t[1]
  if t[2]==1 and t[1]>=y:return t[1]
  if t[2]==2 and t[1]<=a:return t[1]
 if d==0:return Z(b,s,a,y,8)
 m=M(b,s)
 if not m:return-H+p
 m=O(b,s,m,g)
 v=-10**9;w=m[0];f=2;c=a
 for x in m:
  z=-F(Y(b,x),-s,d-1,-y,-c,p+1)
  if z>v:v,w=z,x
  if z>c:c=z;f=0
  if c>=y:f=1;break
 U[k]=(d,v,f,w)
 return v
def B(b,s):
 global n,K
 m=M(b,s)
 if len(m)==1:return m[0]
 n=0;U.clear();w=m[0];m=O(b,s,m,None);d=1
 while d<=16:
  try:
   o=None;v=-10**9;a=-10**9
   for x in m:
    z=-F(Y(b,x),-s,d-1,-10**9,-a,1)
    if z>v:v,o=z,x
    if z>a:a=z
   if o is not None:w=o;m=O(b,s,m,o)
   d+=1
  except C:break
 return w
def W(i):
 f,r=Q[i]
 return chr(97+f)+str(r+1)
def R(p):
 s=p.split();b=[0]*32
 for i,c in enumerate(s[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(c,0)
 return b,1 if s[1]=='b' else-1
X=os.environ.get("MAKEFUN_ENV_URL")
def q(a,o):
 r=u.Request(X+a,data=j.dumps(o).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r)as s:return j.load(s)
 except e.HTTPError as z:sys.exit(f"{a}: HTTP {z.code} {z.read().decode(errors='replace')}")
def h(p,l):
 b,s=R(p)
 if len(l)==1:return l[0]
 m=''.join(W(i)for i in B(b,s))
 return m if m in l else l[0]
if __name__=="__main__":
 while True:
  g=q("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=q("/move",{"game":g["game"],"move":h(g["position"],g["legal_moves"])})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
