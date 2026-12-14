import sys,os,glob
# BFS shortest path, defensive I/O: /input/*.in -> /output/*.out, else stdin->stdout
def solve(t):
    w=t.split();i=1;o=[]
    if not w:return''
    for _ in range(int(w[0])):
        R,C=int(w[i]),int(w[i+1]);i+=2;g=w[i:i+R];i+=R
        s=e=None
        for r in range(R):
            for c,ch in enumerate(g[r]):
                if ch=='S':s=(r,c)
                if ch=='E':e=(r,c)
        d={s:0};q=[s];ans=-1
        for r,c in q:
            if (r,c)==e:ans=d[e];break
            for dr,dc in((1,0),(-1,0),(0,1),(0,-1)):
                n=(r+dr,c+dc)
                if 0<=n[0]<R and 0<=n[1]<C and g[n[0]][n[1]]!='#' and n not in d:
                    d[n]=d[(r,c)]+1;q.append(n)
        o.append(str(ans))
    return'\n'.join(o)+'\n'
fs=sorted(glob.glob('/input/*.in'))
if fs:
    os.makedirs('/output',exist_ok=True)
    for f in fs:open('/output/'+os.path.basename(f)[:-3]+'.out','w').write(solve(open(f).read()))
else:sys.stdout.write(solve(sys.stdin.read()))
