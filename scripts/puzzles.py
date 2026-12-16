import numpy as np, collections, random, json, base64, pickle
V=np.load('build/V.npy'); words=open('build/words.txt').read().split('\n'); idx={w:i for i,w in enumerate(words)}
K=100
q=np.clip(np.round(V/np.abs(V).max()*127),-127,127).astype(np.int8)
Vq=q.astype(np.float32); Vq/=np.linalg.norm(Vq,axis=1,keepdims=True)
S=Vq@Vq.T; np.fill_diagonal(S,-9)
top=np.argpartition(-S,K,axis=1)[:,:K]
nbr=[list(r) for r in top]
pool,_=pickle.load(open('build/dist_100_0.99.pkl','rb'))
def bfs(s):
    par={s:None};q2=collections.deque([s])
    while q2:
        u=q2.popleft()
        for v in nbr[u]:
            if v not in par: par[v]=u;q2.append(v)
    return par
def path(par,t):
    p=[];
    while t is not None: p.append(t);t=par[t]
    return p[::-1]
random.seed(7)
pi=[idx[w] for w in pool]
cands=collections.defaultdict(list)
for a in pi:
    par=bfs(a)
    for b in pi:
        if b in par and b!=a:
            p=path(par,b);L=len(p)-1
            if L in(4,5) and S[a,b]<0.25: cands[L].append((words[a],words[b],[words[x] for x in p]))
print({k:len(v) for k,v in cands.items()})
use=collections.Counter(); puzzles=[]
c4=cands[4][:];c5=cands[5][:];random.shuffle(c4);random.shuffle(c5)
def take(lst):
    for i,(a,b,p) in enumerate(lst):
        if use[a]<3 and use[b]<3 and a not in b and b not in a:
            use[a]+=1;use[b]+=1;lst.pop(i);return dict(s=a,t=b,par=len(p)-1,path=p)
for d in range(400):
    puzzles.append((take(c5) if d%7 in(5,6) else None) or take(c4))

puzzles=[p for p in puzzles if p]
json.dump(dict(words=words,vec=base64.b64encode(q.tobytes()).decode(),dim=q.shape[1],K=K,puzzles=puzzles),open('data.json','w'))
print('data bytes',len(open('data.json').read()))
