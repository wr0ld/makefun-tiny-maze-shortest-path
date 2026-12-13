from glob import*
f=glob('/input/*')[0]
_,*l=open(f).read().split()
a=''
while l:
 r,w=map(int,l[:2]);w+=1;g='#'*w+'#'.join(l[2:r+2])+'#'*w;l=l[r+2:];e=g.find('E');q=v={g.find('S')};d=0
 while q and{e}-q:q={p+x for p in q for x in(1,-1,w,-w)if g[p+x]>'#'}-v;v|=q;d+=1
 a+=f'{d if q else-1}\n'
open('/output/'+f[7:-2]+'out','w').write(a)