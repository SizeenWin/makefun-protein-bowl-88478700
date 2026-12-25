import os,re
p=os.listdir('/input')[0]
d=open('/input/'+p,'rb').read()
o=b''.join(c*int(n) for c,n in re.findall(rb'([a-z])([0-9]+)',d))+b'\n'
os.makedirs('/output',exist_ok=True)
open('/output/'+os.path.splitext(p)[0]+'.out','wb').write(o)






