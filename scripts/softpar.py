"""Recompute par and shortest routes under the soft hop rule.
Hop into a word's top K neighbors costs 1, into its top K2 costs 2, beyond that is not allowed.
Run after puzzles.py. Rewrites data.json in place."""
import numpy as np, json, base64, collections
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
d=json.load(open('data.json'));words=d['words'];idx={w:i for i,w in enumerate(words)};N=len(words)
K,K2=d['K'],500
q=np.frombuffer(base64.b64decode(d['vec']),dtype=np.int8).reshape(N,-1).astype(np.float32)
q/=np.linalg.norm(q,axis=1,keepdims=True)
rows,cols,wts=[],[],[]
for s in range(0,N,1500):
    S=q[s:s+1500]@q.T
    S[np.arange(S.shape[0]),np.arange(s,s+S.shape[0])]=-9
    top=np.argpartition(-S,K2,axis=1)[:,:K2]
    for r in range(S.shape[0]):
        t=top[r][np.argsort(-S[r,top[r]])]
        rows+= [s+r]*K2; cols+=list(t); wts+=[1]*K+[2]*(K2-K)
G=csr_matrix((np.array(wts,dtype=np.float32),(rows,cols)),shape=(N,N))
starts=sorted({idx[p['s']] for p in d['puzzles']})
D,P=dijkstra(G,indices=starts,return_predecessors=True)
row={s:i for i,s in enumerate(starts)}
before=collections.Counter(p['par'] for p in d['puzzles'])
for p in d['puzzles']:
    i,t=row[idx[p['s']]],idx[p['t']]
    path=[t]
    while path[-1]!=idx[p['s']]: path.append(P[i,path[-1]])
    path=path[::-1]
    p['par']=int(D[i,t]); p['path']=[words[x] for x in path]
d['K2']=K2
json.dump(d,open('data.json','w'))
print('par before',sorted(before.items()),'after',sorted(collections.Counter(p['par'] for p in d['puzzles']).items()))
print(d['puzzles'][0])
