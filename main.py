from glob import*
from re import*
p,=glob('/input/*')
open('/output/'+p[7:].rsplit('.',1)[0]+'.out','w').write(str(sum(map(int,findall(rb'took=(\d{1,30})ms',open(p,'rb').read())))))
