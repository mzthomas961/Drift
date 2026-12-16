import gensim.downloader as api, numpy as np, re, os
os.makedirs('build',exist_ok=True)
from wordfreq import top_n_list
m=api.load('glove-wiki-gigaword-100')
stop=set("the a an and or but of to in on at for with by from as is are was were be been being it its this that these those i you he she we they me him her us them my your his our their not no yes do does did have has had will would can could should may might must shall than then there here what which who whom whose when where why how all any some each every both either neither one two three also just only very too so such more most less least own same other another into onto out over under about above below up down off again further once said says".split())
words=[]
seen=set()
for w in top_n_list('en',60000):
    if not re.fullmatch(r'[a-z]{3,14}',w) or w in stop or w not in m.key_to_index: continue
    words.append(w)
    if len(words)>=14000: break
ws=set(words)
# drop simple plurals whose singular is present
words=[w for w in words if not (w.endswith('s') and not w.endswith('ss') and w[:-1] in ws)]
print(len(words))
V=np.array([m[w] for w in words]);V/=np.linalg.norm(V,axis=1,keepdims=True)
idx={w:i for i,w in enumerate(words)}
np.save('build/V.npy',V); open('build/words.txt','w').write('\n'.join(words))
S=V@V.T
np.fill_diagonal(S,-1)
def rank(a,b): return int((S[idx[a]]>S[idx[a],idx[b]]).sum())+1
for a,b in [('ocean','water'),('water','money'),('pizza','italy'),('cat','dog'),('volcano','fire'),('fire','hot'),('king','queen'),('money','bank'),('guitar','music'),('music','dance'),('castle','king'),('ocean','ship'),('ship','pirate'),('coffee','morning'),('dog','bark'),('tree','leaf'),('snow','winter'),('moon','night'),('bee','honey'),('honey','sweet')]:
    print(a,b,round(float(S[idx[a],idx[b]]),2),rank(a,b),rank(b,a))
