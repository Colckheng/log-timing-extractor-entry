import os,re
for f in os.listdir('/input'):
 open(f'/output/{f[:-2]}out','w').write(str(sum(map(int,re.findall(r'took=(\d{1,30})ms',open('/input/'+f).read())))))
