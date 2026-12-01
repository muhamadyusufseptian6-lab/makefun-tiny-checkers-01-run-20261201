import json as j,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
D=15000
M=30000
N=0
T={}
H={}
L=[[0,0]for _ in range(64)]
A=[];S=[];J=[];V=[];Z=[]
Y=(range(2),range(2,4))
def t(x,y):return x*4+y//2 if 0<=x<8 and 0<=y<8 else -1
for q in range(32):
 r=q//4;f=q%4*2+r%2
 A.append(chr(97+f)+str(r+1))
 for a,c in((1,-1),(1,1),(-1,-1),(-1,1)):
  S.append(t(r+a,f+c))
  J.append(t(r+2*a,f+2*c))
 v=[0,1,3,6,10,15,21,0][r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f in(0,7):v-=2
 if r==0:v+=6 if f in(2,6)else 3 if f==4 else 0
 V.append(v);Z.append(3*(min(f,7-f)+min(r,7-r))-6)
X=Exception
def i():
 global N
 N+=1
 if N>D:raise X
def C(q,B,W,K,s,o,p,t,z):
 f=(W,B)[s];g=K>>q&1;y=0
 for d in(range(4)if g else Y[s]):
  m=S[q*4+d]
  if m<0 or not f>>m&1:continue
  n=J[q*4+d]
  if n<0 or o>>n&1:continue
  y=1
  if s==0:B2=B^1<<q|1<<n;W2=W^1<<m
  else:W2=W^1<<q|1<<n;B2=B^1<<m
  K2=K^1<<q|1<<n if g else K
  w=not g and(n>=28,n<4)[s]
  if w:z.append((p+(n,),t+(m,)))
  else:C(n,B2,W2,K2,s,B2|W2,p+(n,),t+(m,),z)
 if not y and len(p)>1:z.append((p,t))
def G(B,W,K,s,k):
 o=(B,W)[s];v=B|W;z=[];m=o
 while m:
  l=m&-m;m^=l;q=l.bit_length()-1
  if k:C(q,B,W,K,s,v,(q,),(),z)
  else:
   g=K>>q&1
   for d in(range(4)if g else Y[s]):
    e=S[q*4+d]
    if e>=0 and not v>>e&1:z.append(((q,e),()))
 return z
def a(B,W,K,s,v):
 p,t=v;f=p[0];e=p[-1];k=K>>f&1
 O=(B,W)[s]^1<<f|1<<e;F=(W,B)[s]
 for q in t:F^=1<<q
 if s==0:B,W=O,F
 else:W,B=O,F
 if k:K=K^1<<f|1<<e
 elif(e>=28,e<4)[s]:K|=1<<e
 return B,W,K
def E(B,W,K,s):
 v=0;b=0;n=0
 for m,u in((B,1),(W,-1)):
  while m:
   l=m&-m;m^=l;q=l.bit_length()-1
   if K>>q&1:v+=u*(130+Z[q]);b+=u*130
   else:v+=u*(100+V[q if u>0 else 31-q]);b+=u*100
   n+=1
 v+=b*(24-n)//96
 return v if s==0 else -v
def q(B,W,K,s,A,Bb,p,C=None):
 i()
 t=E(B,W,K,s)
 if t>=Bb:return Bb
 if t>A:A=t
 if C is None:C=G(B,W,K,s,1)
 if not C:
  if not G(B,W,K,s,0):return -M+p
  return A
 C.sort(key=lambda v:-len(v[1]))
 for v in C:
  B2,W2,K2=a(B,W,K,s,v)
  r=-q(B2,W2,K2,1-s,-Bb,-A,p+1)
  if r>=Bb:return Bb
  if r>A:A=r
 return A
def R(B,W,K,s,d,A,Bb,p):
 i()
 k=(B,W,K,s);z=T.get(k);t=z[3]if z else None
 if z and z[0]>=d and(z[1]==0 or(z[1]==1 and z[2]>=Bb)or(z[1]==2 and z[2]<=A)):return z[2]
 v=G(B,W,K,s,1)or G(B,W,K,s,0)
 if not v:return -M+p
 if d<=0:
  if v[0][1]:return q(B,W,K,s,A,Bb,p,v)
  return E(B,W,K,s)
 o=A;Y2=L[p]
 v.sort(key=lambda x:(100000 if x==t else 0)+64*len(x[1])+(500 if(x[0][0],x[0][-1])in Y2 else 0)+H.get((s,x[0][0],x[0][-1]),0),reverse=True)
 b=-M-1;m=None;f=1
 for x in v:
  B2,W2,K2=a(B,W,K,s,x)
  if f:
   r=-R(B2,W2,K2,1-s,d-1,-Bb,-A,p+1);f=0
  else:
   r=-R(B2,W2,K2,1-s,d-1,-A-1,-A,p+1)
   if A<r<Bb:r=-R(B2,W2,K2,1-s,d-1,-Bb,-A,p+1)
  if r>b:b=r;m=x
  if b>A:A=b
  if A>=Bb:
   if not x[1]:Y2[1]=Y2[0];Y2[0]=(x[0][0],x[0][-1]);H[(s,x[0][0],x[0][-1])]=H.get((s,x[0][0],x[0][-1]),0)+d*d
   break
 T[k]=(d,0 if o<b<Bb else 1 if b>=Bb else 2,b,m)
 return b
def r(B,W,K,s):
 global N
 if len(T)>300000:T.clear()
 v=G(B,W,K,s,1)or G(B,W,K,s,0)
 if len(v)==1:return v[0]
 v.sort(key=lambda x:-len(x[1]))
 b=v[0];e=-M-1;N=0
 for d in range(1,40):
  try:
   o=-M-1;y=b;A=-M
   for i,x in enumerate(v):
    B2,W2,K2=a(B,W,K,s,x)
    if i==0:n=-R(B2,W2,K2,1-s,d-1,-M,M,1)
    else:
     n=-R(B2,W2,K2,1-s,d-1,-A-1,-A,1)
     if n>A:n=-R(B2,W2,K2,1-s,d-1,-M,-A,1)
    if n>o:o=n;y=x
    if o>A:A=o
   b=y;e=o
   v.remove(b);v.insert(0,b)
   if abs(e)>M-100:break
  except X:break
 return b
def P(p):
 f=p.split();B=W=K=0
 for q,x in enumerate(f[0]):
  i="bBwW".find(x)
  if i+1:
   if i<2:B|=1<<q
   else:W|=1<<q
   if i&1:K|=1<<q
 return B,W,K,0 if f[1]=='b' else 1
def O(p,y):
 q=u.Request(U+p,data=j.dumps(y).encode())
 try:
  with u.urlopen(q) as r:return j.load(r)
 except Exception:return{"status":"error"}
while 1:
 w=O("/game",{})
 if w["status"]=="done":break
 while w["status"]=="your_move":
  B,W,K,s=P(w["position"])
  m=r(B,W,K,s)
  t="".join(A[q] for q in m[0])
  z=w["legal_moves"]
  if t not in z:t=z[0]
  y={"game":w["game"],"move":t}
  v=O("/move",y)
  if v["status"]=="error":y["move"]=z[0];v=O("/move",y)
  w=v
