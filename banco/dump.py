import base,sys,os
t=sys.argv[1]
base.Q.clear(); exec(open(t+'.py').read(),{})
F={}
if os.path.exists(f'fix/{t}.py'): g={}; exec(open(f'fix/{t}.py').read(),g); F=g['F']
for i,q in enumerate(base.Q,1):
    if q['chk'] is not None: continue
    o=F.get(i,q['o'])
    if len(o[0])>=1.3*max(len(x) for x in o[1:]):
        print(f"{i}|{q['q']}")
        for x in o: print('  -',x)
