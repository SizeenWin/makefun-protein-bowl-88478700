import sys
sys.setrecursionlimit(10000)
data=list(map(int,sys.stdin.buffer.read().split()))
if not data: sys.exit()
it=iter(data);T=next(it);out=[]
for _ in range(T):
 U=next(it);M=next(it);sets=[]
 for i in range(M):
  k=next(it);m=0
  for j in range(k): m|=1<<next(it)
  sets.append(m)
 full=(1<<U)-1
 # remove dominated/duplicate sets
 sets=sorted(set(sets),key=lambda x:-x.bit_count())
 keep=[]
 for s in sets:
  if not any(s|t==t for t in keep): keep.append(s)
 sets=keep
 # greedy upper bound
 unc=full;best=0
 while unc:
  s=max(sets,key=lambda x:(x&unc).bit_count());unc&=~s;best+=1
 cover=[[] for _ in range(U)]
 for i,s in enumerate(sets):
  x=s
  while x:
   b=x&-x;cover[b.bit_length()-1].append(i);x^=b
 memo={}
 def lb(unc):
  # packing bound: greedily pick elements no single set covers two of
  cnt=0;u=unc
  while u:
   b=u&-u;e=b.bit_length()-1;cnt+=1
   blocked=0
   for i in cover[e]: blocked|=sets[i]
   u&=~blocked
  mx=max((s&unc).bit_count() for s in sets) if unc else 1
  return max(cnt,-(-unc.bit_count()//mx))
 def dfs(unc,used):
  global best
  if not unc:
   best=min(best,used);return
  if used+lb(unc)>=best: return
  if memo.get(unc,10**9)<=used: return
  memo[unc]=used
  # branch on uncovered element with fewest covering sets
  u=unc;choice=None
  while u:
   b=u&-u;e=b.bit_length()-1;c=cover[e]
   if choice is None or len(c)<len(choice): choice=c
   if len(c)<=2: break
   u^=b
  for i in sorted(choice,key=lambda i:-(sets[i]&unc).bit_count()):
   dfs(unc&~sets[i],used+1)
 dfs(full,0)
 out.append(str(best))
sys.stdout.write('\n'.join(out)+'\n')
