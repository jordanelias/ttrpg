import ast,os,sys,collections
root='engine/season'
edges=collections.defaultdict(set)
def resolve(path,node):
    pkg=os.path.dirname(path).replace('/','.')
    if isinstance(node,ast.Import):
        return [a.name for a in node.names]
    if node.level:
        parts=pkg.split('.')
        base=parts[:len(parts)-(node.level-1)]
        m='.'.join(base+([node.module] if node.module else []))
        return [m]+[m+'.'+a.name for a in node.names]
    return [node.module]+[node.module+'.'+a.name for a in node.names]
for dp,dn,fn in os.walk(root):
    if '/tests' in dp or '__pycache__' in dp: continue
    for f in fn:
        if not f.endswith('.py'): continue
        p=os.path.join(dp,f)
        t=ast.parse(open(p).read())
        for n in ast.walk(t):
            if isinstance(n,(ast.Import,ast.ImportFrom)):
                for m in resolve(p,n):
                    if m and (m.startswith('engine.season.') ):
                        edges[p].add(m)
import pickle;pickle.dump(dict(edges),open('/tmp/claude-0/s/820534643000/scratchpad/c1_edges.pkl','wb'))
def top(p): return p.split('/')[2] if p.count('/')>=3 else 'top'
def topm(m):
    s=m.split('.'); return s[2] if len(s)>2 else 'top'
agg=collections.defaultdict(set)
for p,ms in edges.items():
    for m in ms:
        a,b=top(p),topm(m)
        if a!=b: agg[(a,b)].add(p)
for (a,b),ps in sorted(agg.items()): print(a,'->',b,len(ps))
