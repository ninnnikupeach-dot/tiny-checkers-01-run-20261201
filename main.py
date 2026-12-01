import json,os,urllib.request as U
NODE_BUDGET=12000
SE=os.environ.get("MAKEFUN_TRIAL_SEED")or""
N,S=[],[]
for i in range(32):
 r,c=divmod(i,4);o=r&1
 N+=[[i+3+o if r<7 and c>=1-o else -1,i+4+o if r<7 and c<4-o else -1,i-5+o if r and c>=1-o else -1,i-4+o if r and c<4-o else -1]]
 S+=[chr(97+c*2+o)+str(r+1)]
def mid(a,c):
 for d in range(4):
  k=N[a][d]
  if k>=0 and N[k][d]==c:return k
 return-1
def G(b,s):
 J,T=[],[];me,en,fd=('bB','wW',(0,1))if s=='b'else('wW','bB',(2,3))
 def R(i,p,D,u,h):
  f=0
  for d in D:
   k=N[i][d]
   if k<0 or b[k]not in en or k in u:continue
   l=N[k][d]
   if l<0 or(b[l]!='.'and l not in h):continue
   f=1;q=h+[l]
   if(p=='b'and l>27)or(p=='w'and l<4)or not R(l,p,range(4)if p in'BW'else D,u|{k},q):J.append(q)
  return f
 for i,p in enumerate(b):
  if p not in me:continue
  D=range(4)if p in'BW'else fd
  if not R(i,p,D,set(),[i]):
   for d in D:
    k=N[i][d]
    if k>=0 and b[k]=='.':T.append([i,k])
 return J or T
def A(pos,mv):
 b,s,p=pos.split();b=list(b);p=int(p);x=b[mv[0]];b[mv[0]]='.';cap=0
 for i in range(len(mv)-1):
  k=mid(mv[i],mv[i+1])
  if k>=0:b[k]='.';cap=1
 e=mv[-1]
 if x=='b'and e>27:x='B'
 elif x=='w'and e<4:x='W'
 b[e]=x
 return''.join(b)+' '+('w'if s=='b'else'b')+' '+str(0 if cap else p+1)
def E(b,s):
 v=0;n=32-b.count('.')
 for i,p in enumerate(b):
  if p=='.':continue
  r,c=divmod(i,4);g=p in'bB';sg=g*2-1
  if p in'BW':v+=sg*(290+8-2*abs(r-3)-2*abs(c-1))
  else:
   rr=r if g else 7-r;v+=sg*(100+rr*rr*2+(6 if 0<c<3 else 0)+(10 if rr==0 and n>18 else 0)+(18 if rr==6 else 0))
  for d in(range(4)if p in'BW'else((0,1)if g else(2,3))):
   t=N[i][d]
   if t>=0 and b[t]=='.':v+=sg*3
 if n<10 and v:v+=(10-n)*(8 if v>0 else-8)
 return v if s=='b'else-v
nd=0;TT={};KM=[[0,0]for _ in range(64)];H={}
def ab(pos,d,a,w,ply):
 global nd;nd+=1
 b,s,pc=pos.split();pc=int(pc)
 if nd>=NODE_BUDGET or pc>=80:return(0 if pc>=80 else E(b,s)),0
 ms=G(b,s)
 if not ms:return ply-9000,0
 if d<=0 and mid(ms[0][0],ms[0][1])<0:return E(b,s),0
 d=d if d>0 else 0;pl=ply&63;a0=a;hit=TT.get((pos,d,SE))
 if hit:
  sc,mv,fl=hit
  if fl==0 or(fl==1 and sc>=w)or(fl==2 and sc<=a):return sc,mv
  tm=mv
 else:tm=TT.get(pos)
 ms.sort(key=lambda m:(m!=tm,m not in KM[pl],-H.get((m[0],m[-1]),0),-sum((200 if b[k]in'BW'else 100)for i in range(len(m)-1)if(k:=mid(m[i],m[i+1]))>=0)))
 best=ms[0];bs=-99999
 for m in ms:
  if nd>=NODE_BUDGET:break
  sc=-ab(A(pos,m),d-1 if d else 0,-w,-a,ply+1)[0]
  if sc>bs:bs,best=sc,m
  if sc>a:a=sc
  if a>=w:
   KM[pl]=[m,KM[pl][0]];H[m[0],m[-1]]=H.get((m[0],m[-1]),0)+d*d+1;break
 if nd<NODE_BUDGET:
  TT[pos,d,SE]=bs,best,1 if bs>=w else 2 if bs<=a0 else 0;TT[pos]=best
 return bs,best
def ch(pos,L):
 global nd
 if len(L)<2:return L[0]
 b,s,_=pos.split();ms=G(b,s)
 if len(ms)<2:
  t=''.join(S[i]for i in ms[0])if ms else L[0];return t if t in L else L[0]
 nd=0
 if len(TT)>150000:TT.clear()
 bm=ms[0]
 for d in range(1,20):
  if nd>=NODE_BUDGET:break
  _,b1=ab(pos,d,-99999,99999,0)
  if b1 and(nd<NODE_BUDGET or d==1):bm=b1
 t=''.join(S[i]for i in bm)
 return t if t in L else L[0]
if __name__=="__main__":
 O=U.build_opener();EU=os.environ["MAKEFUN_ENV_URL"]
 def post(p,o):return json.load(O.open(U.Request(EU+p,json.dumps(o).encode(),{"Content-Type":"application/json"})))
 while 1:
  g=post("/game",{})
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   L=g["legal_moves"]
   try:m=ch(g["position"],L)
   except:m=L[0]
   g=post("/move",{"game":g["game"],"move":m})
