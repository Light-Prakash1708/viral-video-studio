import sys,os; from film import *
o=sys.argv[1]; os.makedirs(o,exist_ok=True); F=Film(int(sys.argv[2]),int(sys.argv[3])); T=time.time(); sheet(F,[(a.split(':')[0],float(a.split(':')[1])) for a in sys.argv[4:]],o); print('sec/frame',round((time.time()-T)/len(sys.argv[4:]),2))
