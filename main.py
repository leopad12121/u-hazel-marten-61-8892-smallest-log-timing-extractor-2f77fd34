from glob import glob as g
from re import findall as F
f=g('/input/*')[0]
open('/output/'+f[7:-2]+'out','w').write(str(sum(map(int,F(rb'took=(\d{1,30})ms',open(f,'rb').read())))))
