import numpy as np, collections, random, json, sys
V=np.load('build/V.npy'); words=open('build/words.txt').read().split('\n'); idx={w:i for i,w in enumerate(words)}
R=int(sys.argv[1]); C=float(sys.argv[2])
S=V@V.T; np.fill_diagonal(S,-1)
thr=-np.partition(-S,R-1,axis=1)[:,R-1]   # R-th largest per row
A=(S>=thr[:,None])|(S>=C)
deg=A.sum(1); print('deg median',np.median(deg),'min',deg.min())
nbr=[np.nonzero(A[i])[0] for i in range(len(words))]
def bfs(s):
    d={s:0};q=collections.deque([s])
    while q:
        u=q.popleft()
        for v in nbr[u]:
            if v not in d: d[v]=d[u]+1;q.append(v)
    return d
pool="""ocean volcano pizza castle guitar dragon robot pirate jungle desert glacier piano rocket wizard tiger penguin coffee chocolate diamond thunder island forest mountain river garden kitchen hospital library prison church circus museum airport bakery farm village city planet moon star galaxy comet telescope camera painting poetry opera theater movie novel newspaper money bank taxes lawyer doctor nurse soldier king queen prince knight sword shield arrow cannon bomb submarine train bicycle truck helicopter balloon kite umbrella blanket pillow candle lantern mirror clock calendar birthday wedding funeral holiday christmas winter summer autumn spring rain snow storm tornado earthquake fire ice smoke cloud rainbow sunset breakfast dinner sandwich burger cheese bread butter honey sugar salt pepper lemon apple banana grape strawberry tomato potato carrot onion garlic soup salad steak chicken turkey salmon shark whale dolphin octopus crab spider snake lizard frog eagle owl parrot crow bee butterfly horse cow pig sheep goat wolf bear lion elephant giraffe monkey zebra rabbit mouse cat dog baby grandmother teacher student school homework exam science math history music dance football baseball basketball tennis golf chess poker casino lottery jail police detective murder ghost vampire zombie witch magic angel devil heaven hell dream nightmare sleep memory love jealousy anger fear joy silence noise whisper scream laughter tears smile kiss hug letter email phone computer internet password virus vaccine medicine pill surgery skeleton heart brain blood bone skin hair beard tattoo jewelry crown throne empire revolution election president senator democracy war peace treaty flag anthem stadium olympics marathon trophy medal gold silver copper iron steel glass plastic paper cardboard wood stone brick cement tower bridge tunnel highway traffic parking garage basement attic roof window door key lock wallet passport suitcase vacation beach sand shell pearl coral reef sailor captain anchor compass map treasure""".split()
pool=[w for w in dict.fromkeys(pool) if w in idx]
print(len(pool),'pool words')
pi=[idx[w] for w in pool]
D={i:bfs(i) for i in pi}
dist=collections.Counter(D[a].get(b,99) for a in pi for b in pi if a<b)
print(sorted(dist.items()))
import pickle; pickle.dump((pool,{w:{words[k]:v for k,v in D[idx[w]].items() if k in set(pi)} for w in pool}),open(f'build/dist_{R}_{C}.pkl','wb'))
