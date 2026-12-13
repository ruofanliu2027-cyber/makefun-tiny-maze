from glob import*
p,=glob('/input/*')
l=[*open(p)]
i=1;o=''
while l[i:]:
 r,c=map(int,l[i].split());i+=1;w=c+1
 g='#'*w+''.join(l[i:i+r])+'#'*w;i+=r
 e=g.index('E');a=0;f={g.index('S')};v={*f}
 while f and e not in f:
  f={x+d for x in f for d in(1,-1,w,-w)if g[x+d]>'#'}-v;v|=f;a+=1
 o+=f'{a*(e in f)or-1}\n'
open('/output/'+p[7:-2]+'out','w').write(o)