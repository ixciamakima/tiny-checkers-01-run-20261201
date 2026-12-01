import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
F="abcdefgh"
S=[[-1]*4 for _ in range(32)]
J=[[-1]*4 for _ in range(32)]
for q in range(32):
 r=q//4;f=q%4*2+r%2
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   S[q][d]=x*4+y//2;x+=a;y+=b
   if 0<=x<8 and 0<=y<8:J[q][d]=x*4+y//2
A=[0,0,2,4,7,11,16,0]
MP=[0]*32;KP=[0]*32
for q in range(32):
 r=q//4;f=q%4*2+r%2;v=A[r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f==0 or f==7:v-=1
 if r==0:v+=8 if f in(2,6) else 4 if f==4 else 0
 MP[q]=v;KP[q]=3*(min(f,7-f)+min(r,7-r))-6
T={};N=0;L=16000;M=100000
def jp(s,q,k,ds,o,t,c,p,mv,sd):
 a=0
 for d in ds:
  l=J[q][d]
  if l<0 or o>>l&1:continue
  h=S[q][d]
  if not t>>h&1:continue
  a=1;z=c|1<<h
  if not k and (l>27 if sd==0 else l<4):mv.append((s,l,z,p+(l,)))
  else:jp(s,l,k,ds,o^1<<h,t^1<<h,z,p+(l,),mv,sd)
 if not a and c:mv.append((s,q,c,p))
def gn(B,W,K,sd):
 U=B if sd==0 else W;V=W if sd==0 else B;O=B|W;mv=[];p=U
 while p:
  b=p&-p;p^=b;q=b.bit_length()-1;k=K>>q&1
  jp(q,q,k,(0,1,2,3) if k else (0,1) if sd==0 else (2,3),O^b,V,0,(q,),mv,sd)
 if mv:return mv
 p=U
 while p:
  b=p&-p;p^=b;q=b.bit_length()-1;k=K>>q&1
  for d in (0,1,2,3) if k else (0,1) if sd==0 else (2,3):
   t=S[q][d]
   if t>=0 and not O>>t&1:mv.append((q,t,0,(q,t)))
 return mv
def ev(B,W,K,sd):
 m=0;p=0;n=0;b=B
 while b:
  x=b&-b;b^=x;q=x.bit_length()-1;n+=1
  if K>>q&1:m+=200;p+=KP[q]
  else:m+=100;p+=MP[q]
 b=W
 while b:
  x=b&-b;b^=x;q=x.bit_length()-1;n+=1
  if K>>q&1:m-=200;p-=KP[31-q]
  else:m-=100;p-=MP[31-q]
 s=m+p+m*(24-n)//96
 return s if sd==0 else -s
def ch(B,W,K,sd,m,qu):
 f,t,c,_=m
 if sd==0:B=B^1<<f|1<<t;W=W&~c
 else:W=W^1<<f|1<<t;B=B&~c
 K=K&~c
 if K>>f&1:K^=1<<f|1<<t
 elif t>27 if sd==0 else t<4:K|=1<<t
 return B,W,K,sd^1,0 if c else qu+1
def ng(B,W,K,sd,qu,d,a,be,pl):
 global N
 N+=1
 if N>L:raise Exception("n")
 if qu>=40:return 0
 mv=gn(B,W,K,sd)
 if not mv:return -M+pl
 if d<=0 and not mv[0][2]:return ev(B,W,K,sd)
 k=(B,W,K,sd);e=T.get(k);tm=None
 if e and e[0]>=d:
  s=e[1];fl=e[2]
  if fl==1 or fl==2 and s>=be or fl==3 and s<=a:return s
  tm=e[3]
 mv.sort(key=lambda m:(0 if tm and (m[0],m[1],m[2])==tm else 1,-m[2].bit_count()*4-(m[2]&K).bit_count()*2,-(not K>>m[0]&1 and (m[1]>27 if sd==0 else m[1]<4))))
 bs=-M-1;bm=mv[0];a0=a
 for m in mv:
  s=-ng(*ch(B,W,K,sd,m,qu),d-1,-be,-a,pl+1)
  if s>bs:bs=s;bm=m
  if s>a:a=s
  if a>=be:break
 if len(T)>200000:T.clear()
 T[k]=(d,bs,3 if bs<=a0 else 2 if bs>=be else 1,(bm[0],bm[1],bm[2]))
 return bs
def rt(B,W,K,sd,qu):
 global N
 mv=gn(B,W,K,sd)
 if len(mv)==1:return mv[0]
 mv.sort(key=lambda m:-m[2].bit_count())
 best=mv[0]
 N=0
 for d in range(1,11):
  try:
   a=-M-1;sc=[]
   for m in mv:
    s=-ng(*ch(B,W,K,sd,m,qu),d-1,-M-1,-a,1)
    sc.append(s)
    if s>a:a=s
   mv=[m for _,m in sorted(zip(sc,mv),key=lambda x:-x[0])]
   best=mv[0]
   if a>M-200:break
  except Exception:break
 return best
def nm(q):return F[q%4*2+(q//4)%2]+str(q//4+1)
def ps(p):
 B=W=K=0;f=p.split()
 for i,c in enumerate(f[0]):
  if c=='b':B|=1<<i
  elif c=='B':B|=1<<i;K|=1<<i
  elif c=='w':W|=1<<i
  elif c=='W':W|=1<<i;K|=1<<i
 return B,W,K,0 if f[1]=='b' else 1,int(f[2])
def post(p,b):
 r=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as s:return json.load(s)
 except Exception as e:return {"status":"err","code":str(e)}
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 if g.get("status")=="err":sys.exit(1)
 while g.get("status")=="your_move":
  B,W,K,sd,qu=ps(g["position"])
  s="".join(nm(q) for q in rt(B,W,K,sd,qu)[3]);lg=g["legal_moves"]
  if s not in lg:
   print("FB",s,lg,file=sys.stderr)
   c=[x for x in lg if x[:2]==s[:2] and x[-2:]==s[-2:]]
   s=c[0] if c else lg[0]
  g=post("/move",{"game":g["game"],"move":s})
  if g.get("status")=="err":g=post("/game",{})
 print("game",g.get("game"),g.get("outcome"),g.get("reason"),file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
