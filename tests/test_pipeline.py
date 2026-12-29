import sys;sys.path.insert(0,'src')
from pipeline import run
r=run([{'name':'A','email':'a@x.com','amount':'10'},{'name':'A','email':'a@x.com','amount':'10'}])
assert r['quality_score']==50 and len(r['quarantine'])==1
print('ok')