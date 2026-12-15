f=open;from os import*;from bisect import*
g=getenv;i=g('MAKEFUN_INPUT_DIR','/input');o=g('MAKEFUN_OUTPUT_DIR','/output');n='/'+listdir(i)[0];r=''
for l in[*f(i+n)][2::2]:
 t=[]
 for x in map(int,l.split()):j=bisect(t,x-1);t[j:j+1]=x,
 r+=f'{len(t)}\n'
f(o+n[:-2]+'out','w').write(r)