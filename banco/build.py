import json, base, sys
U={'t1':1,'t2':1,'t3':1,'t4':2,'t5':2,'t6':2,'t7':3,'t8':3,'t9':3}
out=[]; vistos=set(); larga=0
for t,u in U.items():
    base.Q.clear(); exec(open(t+'.py').read(),{})
    import os
    F={}
    if os.path.exists(f'fix/{t}.py'): g={}; exec(open(f'fix/{t}.py').read(),g); F=g['F']
    for i,q in enumerate(base.Q,1):
        if i in F:
            assert len(F[i])==4 and q['chk'] is None, (t,i); q['o']=F[i]
        k=q['q'].strip().lower()
        assert k not in vistos, ('enunciado repetido',t,q['q']); vistos.add(k)
        assert len(set(o.strip() for o in q['o']))==4, ('opciones repetidas',t,q['q'])
        if q['chk'] is None and len(q['o'][0])>max(len(o) for o in q['o'][1:]): larga+=1
        if q['chk'] is None and len(q['o'][0])>=1.3*max(len(o) for o in q['o'][1:]): print('  !',t,i,q['q'][:50])
        out.append(dict(id=f'{t}_{i:03d}',u=u,tema=t,q=[q['q']],o=[[o] for o in q['o']],x=[q['x']]))
    print(t,len(base.Q))
g={}; exec(open('fix/stems.py').read(),g)
for o in out:
    if o['id'] in g['Q']: o['q']=[g['Q'].pop(o['id'])]
assert not g['Q'], g['Q']
import re
assert len({o['q'][0] for o in out})==len(out)
mal=[o['id'] for o in out if re.search(r'anterior|mismos datos|mismo proyecto',o['q'][0],re.I)]
assert not mal, ('enunciados que dependen de otro',mal)
print('total',len(out),'correcta más larga',larga, f'{larga/389:.0%} de las conceptuales')
open('../src/banco.js','w').write('// Banco de preguntas generado por banco/build.py. No editar a mano.\nconst BANCO = '+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n')
