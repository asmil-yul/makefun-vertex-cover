# Exact minimum vertex cover, least CPU: reads /input/<id>.in batches
# (T graphs, N<=40) and writes one optimum per line to /output/<id>.out.
import os,sys
sys.setrecursionlimit(10000)
def cover(adj,n):
    # min vertex cover = n - max independent set = n - max clique of complement
    full=(1<<n)-1
    comp=[full&~adj[v]&~(1<<v) for v in range(n)]
    # greedy clique lower bound, several deterministic starts
    best=0
    order=sorted(range(n),key=lambda v:-comp[v].bit_count())
    for s in order[:8]:
        size=0;cand=full
        while cand:
            v=max((x for x in order if cand>>x&1),key=lambda x:(comp[x]&cand).bit_count()) if size else s
            size+=1;cand&=comp[v]
        if size>best:best=size
    # Tomita MCQ branch and bound with greedy colouring bound
    def expand(size,P):
        nonlocal best
        verts=[];colors=[];un=P;c=0
        while un:
            c+=1;avail=un
            while avail:
                l=avail&-avail;v=l.bit_length()-1
                verts.append(v);colors.append(c);un&=~l;avail&=~l;avail&=~comp[v]
        for i in range(len(verts)-1,-1,-1):
            if size+colors[i]<=best:return
            v=verts[i];newP=P&comp[v]
            if newP:expand(size+1,newP)
            elif size+1>best:best=size+1
            P&=~(1<<v)
    expand(0,full)
    return n-best
def main():
    inp=os.environ.get('MAKEFUN_INPUT_DIR','/input')
    out=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
    os.makedirs(out,exist_ok=True)
    for name in sorted(os.listdir(inp)):
        if not name.endswith('.in'):continue
        data=list(map(int,open(os.path.join(inp,name),'rb').read().split()))
        if not data:continue
        it=iter(data);t=next(it);ans=[]
        for _ in range(t):
            n=next(it);m=next(it);adj=[0]*n
            for _ in range(m):
                u=next(it);v=next(it)
                if u!=v:adj[u]|=1<<v;adj[v]|=1<<u
            ans.append(str(cover(adj,n)))
        with open(os.path.join(out,name[:-3]+'.out'),'w') as f:
            f.write('\n'.join(ans)+'\n')
if __name__=='__main__':main()
