import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(2)
N=16000
G="abcdefgh"
Q=lambda r,f:r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 else -1
D=[];J=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4&1);a=[];b=[]
 for d,e in((-1,-1),(-1,1),(1,-1),(1,1)):
  a.append((Q(r+d,f+e),d));b.append((Q(r+d,f+e),Q(r+2*d,f+2*e)))
 D.append(a);J.append(b)
P=[];K=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4&1)
 P.append((0,1,3,6,10,15,22,0)[r]+(3 if f in(3,4) else 1 if f in(2,5) else 0)+(6 if r==0 else 0))
 K.append(max(0,8-int(abs(f-3.5)+abs(r-3.5))))
def E(b):
 s=m=n=0
 for i,p in enumerate(b):
  if p==1:s+=100+P[i];m+=100;n+=1
  elif p==2:s+=300+K[i];m+=300;n+=1
  elif p==-1:s-=100+P[31-i];m-=100;n+=1
  elif p==-2:s-=300+K[31-i];m-=300;n+=1
 return s+int(m*(24-n)/96)
def C(b,s):
 o=[]
 def r(a,p,q,v):
  c=q[-1];f=0
  for m,l in J[c]:
   if l<0 or a[l] or not a[m] or (a[m]>0)==(s>0):continue
   if v==s and ((s>0 and l//4<=c//4) or (s<0 and l//4>=c//4)):continue
   f=1;w=a[m];a[m]=0;a[c]=0;a[l]=v
   if v==s and (l//4==7 if s>0 else l//4==0):o.append((q+(l,),p+(m,)))
   else:r(a,p+(m,),q+(l,),v)
   a[m]=w;a[c]=v;a[l]=0
  if not f and p:o.append((q,p))
 for i,p in enumerate(b):
  if p==s or p==2*s:r(b,(),(i,),p)
 return o
def M(b,s):
 c=C(b,s)
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p==s or p==2*s:
   for t,d in D[i]:
    if t>=0 and not b[t] and (p!=s or (d>0)==(s>0)):o.append(((i,t),()))
 return o
def A(b,m):
 n=list(b);p=n[m[0][0]];n[m[0][0]]=0
 for c in m[1]:n[c]=0
 l=m[0][-1]
 if p==1 and l//4==7:p=2
 elif p==-1 and l//4==0:p=-2
 n[l]=p
 return n
def Z(i):return G[(i%4)*2+(i//4&1)]+str(i//4+1)
def W(m):return "".join(Z(i) for i in m[0])
T={};H={};n=0
class X(Exception):pass
def V(b,s,a,B,c,k):
 global n
 n+=1
 if n>N:raise X
 if c>=40:return 0
 v=E(b)*s
 if v>=B:return B
 if v>a:a=v
 p=C(b,s)
 if not p:
  for i,w in enumerate(b):
   if (w==s or w==2*s) and any(t>=0 and not b[t] and (w!=s or (d>0)==(s>0)) for t,d in D[i]):return a
  return -100000+k
 p.sort(key=lambda m:-max(abs(b[x]) for x in m[1]))
 for m in p:
  v=-V(A(b,m),-s,-B,-a,0,k+1)
  if v>=B:return B
  if v>a:a=v
 return a
def S(b,s,d,a,B,p,c):
 global n
 n+=1
 if n>N:raise X
 if c>=40:return 0,None
 if d<=0:return V(b,s,a,B,c,p),None
 k=(tuple(b),s,c)
 t=T.get(k)
 if t and t[0]>=d:
  _,v,f,m=t
  if f==0 or (f==1 and v>=B) or (f==-1 and v<=a):return v,m
 v=M(b,s)
 if not v:return -100000+p,None
 v.sort(key=lambda m:(0 if t and t[3]==m else 1,-max((abs(b[x]) for x in m[1]),default=0)*10-((1 if (b[m[0][0]]==1 and m[0][-1]>27) or (b[m[0][0]]==-1 and m[0][-1]<4) else 0)*5),-H.get((s,m[0][0],m[0][-1]),0)))
 w=a;best=-10**9;bm=v[0];f=-1
 for j,m in enumerate(v):
  z=A(b,m);q=0 if m[1] else c+1
  if j==0:
   r,_=S(z,-s,d-1,-B,-w,p+1,q);r=-r
  else:
   r,_=S(z,-s,d-1,-w-1,-w,p+1,q);r=-r
   if w<r<B:
    r,_=S(z,-s,d-1,-B,-w,p+1,q);r=-r
  if r>best:best,bm=r,m
  if r>w:
   w=r
   if w>=B:
    f=1;H[(s,m[0][0],m[0][-1])]=H.get((s,m[0][0],m[0][-1]),0)+d*d;break
 else:f=-1 if best<=a else 0
 if len(T)>300000:T.clear()
 T[k]=(d,best,f,bm)
 return best,bm
def Y(b,s,c):
 global n
 v=M(b,s)
 if not v:return None
 if len(v)==1:return v[0]
 n=0;z=v[0]
 try:
  for d in range(1,41):
   _,m=S(b,s,d,-10**9,10**9,0,c)
   if m:z=m
 except X:pass
 return z
def R(p,y):
 for _ in range(3):
  try:
   q=urllib.request.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
   with urllib.request.urlopen(q,timeout=5) as r:return json.load(r)
  except Exception:pass
def O(t):
 f=t.split();b=[0]*32
 for i,ch in enumerate(f[0]):b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(ch,0)
 return b,1 if f[1]=="b" else -1,int(f[2])
def L():
 while 1:
  g=R("/game",{})
  if not g or g["status"] not in("your_move","over"):break
  while g["status"]=="your_move":
   b,s,c=O(g["position"]);m=Y(b,s,c)
   m=W(m) if m else ""
   if m not in g["legal_moves"]:m=g["legal_moves"][0]
   g=R("/move",{"game":g["game"],"move":m})
   if not g:break
if __name__=="__main__":L()
