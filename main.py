import os
i=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output');n,=os.listdir(i);h=open(o+'/'+n[:-2]+'out','w');a=iter(open(i+'/'+n).read().split()[1:])
for r in a:
	w=int(next(a))+1;g='#'*w+'#'.join(next(a)for _ in[0]*int(r))+'#'*w;e=g.index('E');f=v={g.index('S')};d=0
	while e not in f and f:f={q for p in f for q in(p-1,p+1,p-w,p+w)if g[q]>'#'and q not in v};v|=f;d+=1
	h.write(str(d*(e in f)or-1)+'\n')