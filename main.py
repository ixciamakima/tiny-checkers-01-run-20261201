import os,json
from urllib.request import*
U=os.environ['MAKEFUN_ENV_URL']
JM=[[] for _ in range(64)]
ST=[[] for _ in range(64)]
CN=[1,2,3,4,4,3,2,1]
AD=[2,3,6,10,15,21,28,40]
PM=[0]*64
PK=[0]*64
for q in range(64):
 f,r=q%8,q//8
 PM[q]=AD[r]+CN[f]
 PK[q]=2*(CN[f]+CN[r])
 for a,b in((-1,-1),(-1,1),(1,-1),(1,1)):
  x,y=f+a,r+b
  if 0<=x<8 and 0<=y<8:
   ST[q].append(y*8+x)
   p,z=f+2*a,r+2*b
   if 0<=p<8 and 0<=z<8:JM[q].append((y*8+x,z*8+p))
N=[0]
TT={}
class S(Exception):pass
def do(B,W,K,s,m):
 p,c=m;a,b=p[0],p[-1];x=1<<a;y=1<<b;Z=[B,W]
 Z[s]=Z[s]^x|y;Z[1-s]&=~c
 k=(K>>a)&1
 K=K&~x&~c|(y if k or b//8==7-7*s else 0)
 return Z[0],Z[1],K
def cp(B,W,K,s,q,p,c,o):
 a=0
 E=W if s==0 else B
 O=B|W
 g=(K>>q)&1
 for m,t in JM[q]:
  if ((E>>m)&1) and not ((O>>t)&1) and (g or (t>q)==(s==0)):
   a=1
   d=1<<m
   Z=[B,W];Z[s]=Z[s]^(1<<q)|(1<<t);Z[1-s]&=~d;B2,W2=Z
   K2=K&~(1<<q)&~d
   if g:K2|=1<<t
   if not g and t//8==7-7*s:
    K2|=1<<t
    o.append((p+(t,),c|d))
   else:cp(B2,W2,K2,s,t,p+(t,),c|d,o)
 if not a and len(p)>1:o.append((p,c))
def gn(B,W,K,s):
 o=[]
 v=B if s==0 else W
 b=v
 while b:
  l=b&-b;q=l.bit_length()-1;b^=l
  cp(B,W,K,s,q,(q,),0,o)
 if o:
  o.sort(key=lambda m:-m[1].bit_count())
  return o
 b=v
 while b:
  l=b&-b;q=l.bit_length()-1;b^=l
  g=(K>>q)&1
  for t in ST[q]:
   if ((B|W)>>t)&1:continue
   if g or (t>q)==(s==0):o.append(((q,t),0))
 o.sort(key=lambda m:-(m[0][1]//8==7-7*s))
 return o
def ev(B,W,K,s):
 m=0
 p=0
 b=B
 while b:
  l=b&-b;q=l.bit_length()-1;b^=l
  if (K>>q)&1:m+=200;p+=PK[q]
  else:m+=100;p+=PM[q]
 w=W
 while w:
  l=w&-w;q=l.bit_length()-1;w^=l
  if (K>>q)&1:m-=200;p-=PK[q]
  else:m-=100;p-=PM[q^56]
 n=(B|W).bit_count()
 if n<24:m+=m*(24-n)//24
 v=m+p
 return v if s==0 else -v
def sr(B,W,K,s,d,a,b,pl,nc):
 N[0]+=1
 if N[0]>24000:raise S
 if nc>39:return 0
 k=(B,W,K,s,nc)
 e=TT.get(k)
 if e and e[0]>=d:
  v=e[1]
  if e[2]==0:return v
  if e[2]==1 and v>=b:return v
  if e[2]==2 and v<=a:return v
 if d<1:return qs(B,W,K,s,a,b,pl,nc)
 ms=gn(B,W,K,s)
 if not ms:return -100000+pl
 if e and e[3] in ms:
  ms.remove(e[3]);ms.insert(0,e[3])
 o=a
 bv=-10**9
 bm=ms[0]
 for i,m in enumerate(ms):
  B2,W2,K2=do(B,W,K,s,m)
  n2=0 if m[1] else nc+1
  if i:
   v=-sr(B2,W2,K2,1-s,d-1,-a-1,-a,pl+1,n2)
   if a<v<b:v=-sr(B2,W2,K2,1-s,d-1,-b,-a,pl+1,n2)
  else:v=-sr(B2,W2,K2,1-s,d-1,-b,-a,pl+1,n2)
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=b:break
 TT[k]=(d,bv,1 if bv>=b else 2 if bv<=o else 0,bm)
 return bv
def qs(B,W,K,s,a,b,pl,nc):
 N[0]+=1
 if N[0]>24000:raise S
 if nc>39:return 0
 ms=gn(B,W,K,s)
 if not ms:return -100000+pl
 v=ev(B,W,K,s)
 if v>=b:return b
 if v>a:a=v
 if not ms[0][1]:return a
 for m in ms:
  B2,W2,K2=do(B,W,K,s,m)
  v=-qs(B2,W2,K2,1-s,-b,-a,pl+1,0)
  if v>=b:return b
  if v>a:a=v
 return a
def rt(B,W,K,s,nc):
 ms=gn(B,W,K,s)
 if len(ms)<2:return ms[0]
 N[0]=0
 TT.clear()
 bm=ms[0]
 for d in range(1,40):
  nb=bm
  a=-10**9
  bv=-10**9
  try:
   for m in ms:
    B2,W2,K2=do(B,W,K,s,m)
    v=-sr(B2,W2,K2,1-s,d-1,-10**9,-a,1,0 if m[1] else nc+1)
    if v>bv:bv=v;nb=m
    if v>a:a=v
  except S:break
  bm=nb
  ms.remove(bm)
  ms.insert(0,bm)
 return bm
def ps(p):
 t=p.split()
 s=0 if t[1]=='b' else 1
 B=W=K=0
 for i,c in enumerate(t[0]):
  if c!='.':
   q=i//4*8+2*(i%4)+(i//4)%2;x=1<<q
   if c in 'bB':B|=x
   else:W|=x
   if c in 'BW':K|=x
 return B,W,K,s,int(t[2])
def nm(q):return chr(97+q%8)+str(q//8+1)
def best(p):
 B,W,K,s,nc=ps(p)
 m=rt(B,W,K,s,nc)
 return ''.join(nm(q) for q in m[0])
def post(p,o):
 r=Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 with urlopen(r) as x:return json.load(x)
if __name__=='__main__':
 while 1:
  g=post('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   m=best(g['position'])
   lm=g.get('legal_moves') or [m]
   if m not in lm:m=lm[0]
   try:g=post('/move',{'game':g['game'],'move':m})
   except Exception:
    try:g=post('/move',{'game':g['game'],'move':lm[0]})
    except Exception:break
