import json,os,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or 1/0
R=[i//4 for i in range(32)]
F=[(i%4)*2+(i//4)%2 for i in range(32)]
ST=[[-1]*4 for _ in range(32)];JM=[[-1]*4 for _ in range(32)];MD=[[-1]*4 for _ in range(32)]
for i in range(32):
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r,f=R[i]+a,F[i]+b
  if 0<=r<8 and 0<=f<8:
   ST[i][d]=r*4+f//2;r+=a;f+=b
   if 0<=r<8 and 0<=f<8:JM[i][d]=r*4+f//2;MD[i][d]=ST[i][d]
C=2654435761
Z=[[((i*97+j*13)*C)&((1<<64)-1) for j in range(5)] for i in range(32)]
ZS=1<<63
PM=[R[i]*R[i]//3+2*(2<=F[i]<=5)+((4-abs(F[i]-4))*2 if R[i]==0 else 0) for i in range(32)]
PK=[3*(min(F[i],7-F[i])+min(R[i],7-R[i]))-6 for i in range(32)]
T={};N=0;NB=10000;K=0;A=ValueError;M=10**6
KL=[[0,0] for _ in range(64)];HI=[0]*1024
def ev(b,s):
 v=0;m=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1
   if p>0:
    if p==1:v+=100+PM[i];m+=100
    else:v+=175+PK[i];m+=175
   elif p==-1:v-=100+PM[31-i];m-=100
   else:v-=175+PK[31-i];m-=175
 v+=m*(24-n)//96
 return v if s>0 else -v
def jp(b,s,i,p,ds,mn,pa,ca,cv,out):
 g=0
 for d in ds:
  m=MD[i][d];j=JM[i][d]
  if j>=0 and b[m]*s<0 and not b[j]:
   g=1;q=b[m];b[m]=0;b[i]=0;b[j]=p
   v=cv+(100 if abs(q)==1 else 175)
   if mn and R[j]==(s+1)*7//2:out.append((pa+(j,),ca+((m,q),),v+60))
   else:jp(b,s,j,p,ds,mn,pa+(j,),ca+((m,q),),v,out)
   b[m]=q;b[i]=p;b[j]=0
 if not g and len(pa)>1:out.append((pa,ca,cv))
def gen(b,s):
 c=[];q=[]
 for i,p in enumerate(b):
  if p*s>0:
   k=abs(p);ds=(0,1,2,3) if k==2 else (0,1) if s>0 else (2,3)
   jp(b,s,i,p,ds,k==1,(i,),(),0,c)
   for d in ds:
    j=ST[i][d]
    if j>=0 and not b[j]:q.append(((i,j),(),60 if k==1 and R[j]==(s+1)*7//2 else 0))
 return (c,1) if c else (q,0)
def do(b,m,s):
 global K
 pa,ca=m[0],m[1];p=b[pa[0]];K^=Z[pa[0]][p+2];b[pa[0]]=0
 for c,v in ca:K^=Z[c][v+2];b[c]=0
 q=p*2 if abs(p)==1 and R[pa[-1]]==(s+1)*7//2 else p
 K^=Z[pa[-1]][q+2];b[pa[-1]]=q;K^=ZS
 return p
def un(b,m,s,p):
 global K
 pa,ca=m[0],m[1];q=b[pa[-1]];K^=Z[pa[-1]][q+2];b[pa[-1]]=0
 for c,v in ca:K^=Z[c][v+2];b[c]=v
 K^=Z[pa[0]][p+2];b[pa[0]]=p;K^=ZS
def sr(b,s,d,a,be,pl,nc):
 global N
 N+=1
 if N>NB:raise A
 if nc>=40:return 0
 us=nc+d<38
 e=T.get(K) if us else None
 if e and e[0]>=d and(e[1]==1 or e[1]==2 and e[2]>=be or e[1]==3 and e[2]<=a):return e[2]
 mv,cp=gen(b,s)
 if not mv:return -100000+pl
 if d<=0 and not cp:return ev(b,s)
 mv.sort(key=lambda m:-(m[2]+(4000 if m in KL[pl] else 0)+HI[m[0][0]*32+m[0][-1]]))
 if e and e[3] in mv:mv.remove(e[3]);mv.insert(0,e[3])
 o=a;bv=-M;bm=None
 for j,m in enumerate(mv):
  p=do(b,m,s)
  try:
   if j:v=-sr(b,-s,d-1,-a-1,-a,pl+1,0 if m[1] else nc+1)
   else:v=-sr(b,-s,d-1,-be,-a,pl+1,0 if m[1] else nc+1)
   if j and a<v<be:v=-sr(b,-s,d-1,-be,-a,pl+1,0 if m[1] else nc+1)
  finally:un(b,m,s,p)
  if v>bv:bv=v;bm=m
  if bv>a:a=bv
  if a>=be:
   if not m[1]:KL[pl][1]=KL[pl][0];KL[pl][0]=m;HI[m[0][0]*32+m[0][-1]]+=d*d
   break
 if us:T[K]=(d,1 if o<bv<be else 2 if bv>=be else 3,bv,bm)
 return bv
def root(b,s,nc):
 mv,cp=gen(b,s)
 if len(mv)==1:return mv[0]
 best=mv[0];bm=sorted(mv,key=lambda m:-m[2])
 for d in range(1,11+2*(sum(1 for p in b if p)<7)):
  global N;N=0
  try:
   e=T.get(K)
   if e and e[3] in bm:bm.remove(e[3]);bm.insert(0,e[3])
   bv=-M;bb=bm[0]
   for m in bm:
    p=do(b,m,s)
    try:v=-sr(b,-s,d-1,-M,M,1,0 if m[1] else nc+1)
    finally:un(b,m,s,p)
    if v>bv:bv=v;bb=m
   best=bb
  except A:break
 return best
def post(p,body):
 r=u.Request(E+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 with u.urlopen(r) as x:return json.load(x)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  f=g["position"].split();b=[(0,1,2,-1,-2)[".bBwW".index(c)] for c in f[0]]
  s=2*(f[1]=="b")-1;K=ZS*(s<0)
  for i,p in enumerate(b):
   if p:K^=Z[i][p+2]
  m=root(b,s,int(f[2]));mv="".join(chr(97+F[i])+str(R[i]+1) for i in m[0])
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
