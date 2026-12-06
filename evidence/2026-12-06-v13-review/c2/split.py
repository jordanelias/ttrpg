import ast,sys,tokenize,io
def prof(p):
    src=open(p).read(); lines=src.splitlines(); t=ast.parse(src)
    doc=set()
    for n in ast.walk(t):
        if isinstance(n,(ast.FunctionDef,ast.ClassDef,ast.Module,ast.AsyncFunctionDef)):
            b=n.body
            if b and isinstance(b[0],ast.Expr) and isinstance(getattr(b[0],'value',None),ast.Constant) and isinstance(b[0].value.value,str):
                for i in range(b[0].lineno,b[0].end_lineno+1): doc.add(i)
    com=0;blank=0
    for i,l in enumerate(lines,1):
        s=l.strip()
        if not s: blank+=1
        elif s.startswith('#') and i not in doc: com+=1
    code=len(lines)-len(doc)-com-blank
    nd=sum(isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) for n in ast.walk(t))
    # top-level data: assigns of big literals
    lit=0
    for n in t.body:
        if isinstance(n,(ast.Assign,ast.AnnAssign)) and isinstance(getattr(n,'value',None),(ast.Dict,ast.List,ast.Tuple,ast.Set)):
            lit+=n.end_lineno-n.lineno+1
    return len(lines),len(doc),com,blank,code,nd,lit
for p in sys.argv[1:]:
    print(p,'total/doc/comment/blank/code/defs/toplevel-literal-lines',prof(p))
