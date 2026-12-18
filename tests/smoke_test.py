"""Prueba completa con IA simulada:  NODE_MODULES=/ruta/node_modules python3 tests/smoke_test.py   (necesita axe-core en NODE_MODULES)"""
import asyncio, sys, pathlib, json, os, zipfile, csv, io
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from forja_test import Harness
ROOT = pathlib.Path(__file__).resolve().parent.parent; CAP = pathlib.Path(os.environ.get('CAPTURAS', '/tmp/cap')); CAP.mkdir(exist_ok=True); TMP = pathlib.Path('/tmp/ext'); TMP.mkdir(exist_ok=True)
AXE = (pathlib.Path(os.environ['NODE_MODULES'])/'axe-core/axe.min.js').read_text(); PASS = 'tres gatos verdes'
M = {'fuga': '', 'cita': True, 'err': None}
async def reply(prov, system, user, info):
    if M['err']: return M['err']
    if 'rival' in system: return ('j', {'cita': 'impuesto al carbono' if M['cita'] else 'una frase que nadie escribió', 'pregunta': '¿Quién lo paga de verdad?'})
    return ('t', f'Vas bien encaminado. El resultado es {M["fuga"]}. ¿Qué igualas primero?')
async def main():
    res = []
    def check(n, c, x=''): res.append(bool(c)); print('✓' if c else '✕', n, x if not c or str(x).startswith('·') else '')
    async with Harness(ROOT/'index.html', reply) as h:
        p = h.page; ev = p.evaluate; txt = p.inner_text
        async def practica(n_t=12, bien=.8, n_g=13):
            await ev("""([nt,ng,b])=>{const r=azar(S.aid);let t=S.ev.length?S.ev.at(-1).t:Date.now()-4*DIA;for(let i=0;i<nt;i++){const x=BANCO[(i*37)%BANCO.length],ok=r.u()<b;anade(S.ev,{t:t+=9e6,k:'t',id:x.id,u:x.u,r:ok?0:1,c:2,ms:12000,ok})}for(let i=0;i<ng;i++)for(const s of ['a','b']){const id=TIPOS[i],sem=S.aid+s,g=problema(id,sem),ok=r.u()<b;anade(S.ev,{t:t+=3e6,k:'g',id,u:GEN[id].u,sem,r:String(ok?g.v:g.mal[0][0]),c:2,ms:90000,ok})}guarda()}""", [n_t, n_g, bien])
        check('CSP bloquea otros orígenes', await h.csp_bloquea()); check('sin librerías externas', 'cdnjs.cloudflare.com/ajax' not in (ROOT/'index.html').read_text().split('<style>')[0])
        check('no faltan traducciones del HTML', await h.faltan_traducciones() == [], await h.faltan_traducciones())
        for prov, m in (('openai', 'gpt-5-mini'), ('gemini', 'gemini-2.5-pro'), ('anthropic', 'claude-sonnet-4-5')):
            ops = await h.modelos(prov); check(f'modelos de la clave ({prov})', m in ops and '__otro' in ops)
        await p.keyboard.press('Escape'); await ev("localStorage.clear()")
        # ejemplo sin clave: panel ficticio
        await h.shot(str(CAP/'inicio.png')); await p.click('#btnEjemplo'); await p.wait_for_timeout(300); check('ejemplo: panel con 6 estudiantes ficticios, sin clave', await p.locator('.ex-cl tbody tr').count() == 6); await h.shot(str(CAP/'demo.png'))
        d = await ev("orden().map(a=>[SES.d.ent[a].alumno.n,evDe(a).nota,avisosDe(a).map(x=>x[0])])"); print('·', d)
        check('ejemplo: la copia manipulada se detecta', all(x in d[5][2] for x in ('dif', 'cad', 'igual')) and 'dif' not in d[3][2] and 'cad' not in d[0][2]); check('ejemplo: no toca la actividad propia', await ev("S.ev.length===0"))
        await p.click('.ex-cl tbody tr:last-child button'); await p.wait_for_timeout(200); await h.shot(str(CAP/'ficha.png')); await p.click('#fiV'); await p.click('#pfBl'); check('salir del ejemplo vuelve a pedir contraseña', await p.locator('#fCr').count() == 1 and await p.locator('.ex-cl').count() == 0)
        # crear clase
        await p.fill('#nCl', 'Grupo 1578'); await p.fill('#pa1', 'corta'); await p.fill('#pa2', 'corta'); await p.click('#fCr button[type=submit]'); check('contraseña corta rechazada', '12' in await txt('#pfE'))
        await p.fill('#pa1', PASS); await p.fill('#pa2', PASS + 'x'); await p.click('#fCr button[type=submit]'); check('contraseñas distintas rechazadas', 'coinciden' in await txt('#pfE'))
        await p.fill('#pa2', PASS); await p.click('#fCr button[type=submit]'); await p.wait_for_selector('#clUrl'); url = await p.input_value('#clUrl'); check('clase creada con enlace', '#clase=' in url); await h.shot(str(CAP/'clase.png'))
        await h.descarga('#clFic', TMP/'ficha.json'); await h.descarga('#clBak', TMP/'clase.json'); b = (TMP/'clase.json').read_text(); check('la copia no lleva la contraseña ni la clave privada', PASS not in b and '"kty"' not in b)
        raw = await ev("kv('readonly',s=>s.get('profe')).then(x=>JSON.stringify(x))"); check('en el navegador tampoco', PASS not in raw and '"kty"' not in raw)
        await p.click('#pfBl'); await p.fill('#paA', 'no es esta clave'); await p.click('#fAb button'); await h.esp("$('pfE').textContent.includes('no es correcta')"); check('contraseña errónea no abre', await ev("SES===null"))
        # LABORATORIO
        for k in ('mer', 'pig', 'per', 'via', 'van'):
            await ev(f"S.lab.id='{k}';go(1)"); check(f'{k}: comprobar exige predicción', await p.is_disabled('#labOk')); o = await ev(f"(()=>{{const q=parLab('{k}',labSt('{k}').sem),l=LABS['{k}'],c=l.ctl(q);return [l.pred(q),+(Math.round((l.opt(q)-c.min)/c.step)*c.step+c.min).toFixed(3)]}})()")
            await p.click(f'#lp{o[0]}'); await p.evaluate("v=>{const x=$('labX');x.value=v;x.dispatchEvent(new Event('input'))}", o[1]); await p.wait_for_timeout(60); await h.shot(str(CAP/f'lab_{k}.png')); await p.click('#labOk'); t = await txt('#labR'); check(f'{k}: reto correcto', t.count('✓') == 2 and await ev("S.ev.at(-1).ok"), t)
        await p.click('#labN'); await p.click('#lp2'); await p.click('#labOk'); check('laboratorio: fallo detectado', '✕' in await txt('#labR')); await p.focus('#lt_van'); await p.keyboard.press('ArrowLeft'); check('pestañas con flechas', await ev("S.lab.id") == 'via')
        # PROBLEMAS
        for i, k in enumerate(await ev("TIPOS")):
            await ev(f"go(2)"); await p.select_option('#selP', k); g = await ev("(()=>{const g=problema(S.pb.id,S.pb.sem);return [num(g.v,2),num(g.mal[0][0],3),g.mal[0][1]()]})()")
            await p.fill('#inP', g[1]); await p.click('#cf3'); await p.click('#pbOk'); t = await txt('#pbBox'); ok1 = '✕' in t and g[2] in t; await p.click('#pbOtro'); v = await ev("num(problema(S.pb.id,S.pb.sem).v,2)"); await p.fill('#inP', v); await p.click('#cf2'); await p.click('#pbOk'); t2 = await txt('#pbBox'); check(f'problema {k}: diagnostica el error típico y acepta la solución', ok1 and 'Correcto' in t2, (g, t[:300], v, t2[:300]))
        await h.shot(str(CAP/'problema.png'))
        # IA: pista
        await p.click('#pbSig'); await p.click('#pbIA'); check('sin clave se abren los ajustes', await ev("$('mIA').classList.contains('on')")); await p.keyboard.press('Escape'); await ev("localStorage.setItem('ia_openai_key','sk-test')")
        M['fuga'] = await ev("num(problema(S.pb.id,S.pb.sem).v)"); await ev("S.al.n='Lucía Pérez Gil'"); await p.fill('#inP', 'x'); await p.click('#pbIA'); await p.wait_for_selector('#mEnvio.on'); check('aviso previo con muestra', 'ENUNCIADO' in await txt('#envioTxt')); await p.keyboard.press('Escape'); check('cancelar no envía nada', len(h.seen) == 0)
        await p.click('#pbIA'); await p.check('#envioOk'); await p.click('#envioSi'); await h.esp("!!S.pb.ia"); t = await txt('#pbBox .ex-m'); check('el código quita la solución que suelta la IA', M['fuga'] not in t and '¿Qué igualas' in t, (M['fuga'], t)); check('la solución no viaja a la IA', 'SOLUCIÓN' not in h.seen[-1]['user'].upper())
        # TEST
        await ev("go(3)"); 
        for i in range(6):
            q = await ev("S.pt.id"); await p.click(f'#ptBox [data-o="{0 if i%2==0 else 2}"]'); await p.click('#ct2'); await p.click('#ptOk'); check(f'test {q}', ('✓' if i % 2 == 0 else '✕') in await txt('#ptBox [role=status]')); 
            if i == 1: await h.shot(str(CAP/'test.png'))
            await p.click('#ptSig')
        # TEMAS y filtro del test
        await ev("go(7)"); await p.select_option('#vtSel', 't8'); check('temas: muestra los apuntes del tema 8', 'Instrumentos de política ambiental' in await txt('#forBox') and 'Ideas que hay que dominar' in await txt('#forBox')); await h.shot(str(CAP/'temas.png'))
        await p.click('#vtPr'); await p.wait_for_timeout(150); check('practicar este tema lleva al test filtrado', await ev("S.ft==='t8'&&$$('.screen.on')[0].dataset.step==='3'&&itemDe(S.pt.id).tema==='t8'"))
        for i in range(4):
            await p.click('#ptBox [data-o="0"]'); await p.click('#ct2'); await p.click('#ptOk'); check(f'test filtrado {i}: sigue en el tema 8', await ev("itemDe(S.pt.id).tema==='t8'")); await p.click('#ptSig')
        await h.shot(str(CAP/'test_tema.png')); await p.select_option('#ptTema', ''); check('quitar el filtro', await ev("S.ft===null"))
        await ev("go(6)"); check('progreso por temas', 'Test por temas' in await txt('#prBox')); await h.shot(str(CAP/'progreso.png'))
        # SIMULACRO
        await ev("go(4)"); await p.click('#smIni'); await p.click('#simBox [data-o="0"]'); await p.click('#smS'); await p.click('#simBox [data-o="1"]'); await h.shot(str(CAP/'sim.png'))
        await ev("(()=>{examen(S.sim.sem).forEach((q,i)=>{if(i>1&&i<33)S.sim.r[i]=q.k==='g'?num(problema(q.id,q.sem).v):0});S.sim.i=33;pintaSim()})()"); await p.click('#smF'); check('simulacro: avisa de las que quedan en blanco', 'blanco' in await txt('#smE') and not await ev("S.sim.fin")); await p.click('#smF'); r = await ev("S.ev.at(-1).ok"); check('simulacro: 29·0,1 − 0,025 + 3·0,5 = 4,375', abs(r-4.375) < 1e-9, r); await h.shot(str(CAP/'simres.png')); await p.click('#smN')
        # PROGRAMA
        await ev("go(5)"); await p.click('#pgAdd'); await p.select_option('#pgF0', 'ext'); await p.select_option('#pgI0', 'eti'); check('encaje débil avisado', 'poco habitual' in await txt('.ex-enc')); await p.select_option('#pgI0', 'imp'); check('encaje habitual', 'habitual en los manuales' in await txt('.ex-enc'))
        await p.fill('#pgtxt0', 'Un impuesto al carbono. Contacto lucia@umh.es, Lucía Pérez'); await p.click('#enP'); await p.fill('#enA', 'Lo devolvemos a los hogares con menos renta cada año.'); await p.click('#enG'); check('respuesta guardada', await ev("S.prog.ens.length") == 1)
        await p.click('#enIA'); await h.esp("PREGAC&&PREGAC.ia"); u = h.seen[-1]['user']; check('IA del programa: datos personales enmascarados', 'lucia@' not in u and 'Pérez' not in u and 'impuesto al carbono' in u, u); check('cita verificada se muestra', '«impuesto al carbono»' in await txt('.ex-q')); await h.shot(str(CAP/'programa.png'))
        await ev("PREGAC=null;pintaProg()"); M['cita'] = False; await p.click('#enIA'); await h.esp("PREGAC&&PREGAC.ia"); check('cita inventada se descarta', 'nadie escribió' not in await txt('.ex-q'))
        await ev("PREGAC=null;pintaProg()"); M['err'] = ('err', 401, '{"error":{"message":"bad key","code":"invalid_api_key"}}'); await p.click('#enIA'); await h.esp("/clave/.test($('enE').textContent)"); check('error de IA comprensible', True); M['err'] = None
        # ENTREGA
        await practica(); await ev("go(6)"); await p.click('#btnEnt'); check('entregar exige clase', 'únete' in await txt('#entE')); await p.fill('#inCl', 'https://x/#clase=basura'); await p.click('#fCl button'); await h.esp("$('entE').textContent.includes('no es válido')"); check('enlace inválido rechazado', True)
        await p.fill('#inCl', url); await p.click('#fCl button'); await h.esp("S.clase&&$('entE').textContent.includes('unido')"); check('unirse con el enlace', await ev("S.clase.nombre") == 'Grupo 1578'); await p.fill('#alN', 'Ana'); await p.click('#btnEnt'); check('entregar exige nombre completo', 'nombre' in await txt('#entE')); await p.fill('#alN', '=Ana Núñez Vera'); await h.shot(str(CAP/'entrega.png'))
        n1 = await h.descarga('#btnEnt', TMP/'ana.json'); check('nombre del fichero', n1.startswith('externalia_ana_nunez_vera_')); j = (TMP/'ana.json').read_text(); check('la entrega no es legible', 'Núñez' not in j and 'eventos' not in j and len(j) > 3000)
        await h.descarga('#cpD', TMP/'copia.json'); check('la copia de seguridad no lleva claves de IA', 'sk-test' not in (TMP/'copia.json').read_text())
        base = await ev("JSON.stringify(S)")
        for i, (n, b, f) in enumerate((('Blas Soto Ríos', .5, ''), ('Cira Mas Pla', .9, "S.ev[3].ok=!S.ev[3].ok;S.ev.filter(e=>e.k==='g').slice(0,4).forEach(e=>e.ok=true)"), ('Copia De Blas', .5, ''))):
            if i != 2: await ev("([n])=>{S={...S,aid:uid('a')+uid(),al:{n,id:''},ev:[],prog:vacioProg()}}", [n]); await practica(30, b, 13); await ev(f)
            else: await ev("()=>{const e=JSON.parse(localStorage._b);S={...S,aid:uid('a')+uid(),al:{n:'Copia De Blas',id:''},ev:e}}")
            if i == 0: await ev("localStorage._b=JSON.stringify(S.ev)")
            await ev("go(6)"); await h.descarga('#btnEnt', TMP/f'e{i}.json')
        x = json.loads(j); x['d'] = x['d'][:80] + ('A' if x['d'][80] != 'A' else 'B') + x['d'][81:]; (TMP/'rota.json').write_text(json.dumps(x)); x = json.loads(j); x['clase'] = 'otra'; (TMP/'otra.json').write_text(json.dumps(x)); (TMP/'nada.json').write_text('{"a":1'); await ev("localStorage.removeItem('_b')")
        # xss en una entrega maliciosa
        await ev("()=>{S={...S,aid:'x1',al:{n:'Zz <img src=x onerror=window.XSS=1> Malo',id:'<b>'},ev:[{k:'g',id:'eq',sem:'a',r:'<img src=x onerror=window.XSS=1>',ok:true,t:1,h:'1'},{k:'x',id:'sim',sem:'z',r:'no',ok:99,t:2},{k:'t',id:'1a',u:1,r:0,ok:true,t:'hola'}],prog:{lema:'<img src=x onerror=window.XSS=1>',med:[{f:'zz',i:'zz',txt:'<script>window.XSS=1<\\/script>'}],ens:[{q:'<img src=x onerror=window.XSS=1>',a:'<b>a'}]}};go(6)}"); await h.descarga('#btnEnt', TMP/'malo.json')
        # PANEL
        await ev("go(8)"); await p.fill('#paA', PASS); await p.click('#fAb button'); await p.wait_for_selector('#pfF', state='attached')
        fs = [str(TMP/f) for f in ('ana.json', 'e0.json', 'e1.json', 'e2.json', 'malo.json', 'rota.json', 'otra.json', 'nada.json', 'copia.json', 'ana.json')]; await p.set_input_files('#pfF', fs); await h.esp("$('pfI')&&$('pfI').textContent.includes('Nuevas')"); t = await txt('#pfI'); check('carga: 5 nuevas, 1 repetida y 4 rechazadas con su motivo', 'Nuevas: 5' in t and 'Ya cargadas: 1' in t and all(q in t for q in ('alterada', 'otra clase', 'no es una entrega', 'copia de seguridad')), t)
        d = {q[0]: q[1:] for q in await ev("orden().map(a=>[SES.d.ent[a].alumno.n,evDe(a).nota,avisosDe(a).map(x=>x[0])])")}; print('·', d)
        check('avisos: manipulación y copia', 'dif' in d['Cira Mas Pla'][1] and 'cad' in d['Cira Mas Pla'][1] and 'igual' in d['Copia De Blas'][1] and 'igual' in d['Blas Soto Ríos'][1] and d['=Ana Núñez Vera'][1] == [], d); check('la nota coincide con un cálculo aparte', await ev("""(()=>{const a=orden()[0],e=SES.d.ent[a],m=x=>x.reduce((s,y)=>s+y,0)/x.length,u={};e.eventos.filter(x=>x.k==='t').forEach(x=>u[x.id]=x.r===0);const t=m([1,2,3].map(k=>Math.min(1,Object.keys(u).filter(i=>u[i]&&itemDe(i).u===k).length/40))),g=m(TIPOS.map(i=>e.eventos.filter(x=>x.k==='g'&&x.id===i).slice(-2).filter(x=>x.ok).length/2)),l=new Set(e.eventos.filter(x=>x.k==='l'&&x.ok).map(x=>x.id)).size/5,s=4.375/5;return Math.abs(Math.round((25*t+35*g+15*l+25*s)/100*100)/10-evDe(a).nota)<1e-9})()"""))
        await h.shot(str(CAP/'panel.png')); await p.locator('.ex-lk', has_text='Malo').click(); await p.wait_for_timeout(200); check('entrega maliciosa: sin ejecución de código', not await ev("!!window.XSS")); await p.click('#fiV')
        await p.click('#pfRev'); a0 = await ev("FICHA"); await h.shot(str(CAP/'ficha2.png')); await p.fill('#fiNo', '11'); await p.click('#fNo button[type=submit]'); check('nota fuera de rango rechazada', '0 y 10' in await txt('#fiE')); await p.fill('#fiC', 'Buen trabajo; repasa permisos.'); await p.fill('#fiNo', '8,5'); await p.click('#fNo button[type=submit]'); await h.esp(f"FICHA!=='{a0}'"); check('confirmar pasa al siguiente', await ev(f"SES.d.cal['{a0}'].nota===8.5&&FICHA!==null"))
        check('borrar una entrega pide confirmación', (await p.click('#fiX'), 'otra vez' in await txt('#fiE'))[1]); await p.click('#fiV')
        await p.click('#dCrit summary'); await p.fill('#w_e', '20'); await p.click('#cAp'); await p.wait_for_timeout(200); check('programa con peso: falta puntuarlo', await ev("orden().every(a=>evDe(a).nota===null)")); await p.click('.ex-cl tbody tr:nth-child(1) button')
        for i in range(5): await p.select_option(f'#ru{i}', '2'); await p.wait_for_timeout(60)
        check('rúbrica completa: vuelve la propuesta', await ev("evDe(FICHA).p.e===10&&evDe(FICHA).nota!==null")); await h.descarga('#fiW', TMP/'inf.docx'); import docx
        D = docx.Document(TMP/'inf.docx'); t = '\n'.join(q.text for q in D.paragraphs); check('informe Word legible', 'Nota confirmada: 8,5' in t and 'repasa permisos' in t and len(D.tables) == 1, t); await p.click('#fiV')
        await h.descarga('#pfCsv', TMP/'n.csv'); rw = list(csv.reader(io.StringIO((TMP/'n.csv').read_text('utf-8-sig')), delimiter=';')); check('CSV: 5 filas, fórmulas neutralizadas y nota confirmada', len(rw) == 6 and any(q[0].startswith("'=Ana") and q[9] == '8,5' for q in rw), rw)
        await h.descarga('#pfZip', TMP/'i.zip'); check('ZIP con 5 informes', len(zipfile.ZipFile(TMP/'i.zip').namelist()) == 5)
        # persistencia, entrega nueva y contraseña
        raw = await ev("kv('readonly',s=>s.get('profe')).then(x=>JSON.stringify(x))"); check('entregas y notas guardadas cifradas', 'Núñez' not in raw and 'permisos' not in raw); await p.reload(); await p.wait_for_timeout(500); await ev("go(8)"); check('al recargar pide la contraseña', await ev("SES===null") and await p.locator('#fAb').count() == 1)
        await p.fill('#paA', PASS); await p.click('#fAb button'); await p.wait_for_selector('.ex-cl'); check('notas conservadas', await ev(f"SES.d.cal['{a0}'].nota===8.5"))
        await ev("b=>{S=JSON.parse(b)}", base); await ev("()=>{S.al.n='=Ana Núñez Vera';go(6)}"); await h.descarga('#btnEnt', TMP/'ana2.json'); await ev("go(8)"); await p.set_input_files('#pfF', str(TMP/'ana2.json')); await h.esp("$('pfI').textContent.includes('Actualizadas: 1')"); check('entrega más reciente: sustituye y vuelve a pendiente', await ev(f"!SES.d.cal['{a0}'].ok&&SES.d.cal['{a0}'].cambio"))
        await p.locator('summary', has_text='Contraseña y borrado').click(); await p.fill('#pn1', 'cuatro perros azules'); await p.fill('#pn2', 'cuatro perros azules'); await p.click('#fPa button[type=submit]'); await h.esp("$('paE').textContent.includes('cambiada')"); await h.descarga('#clBak', TMP/'clase2.json')
        await p.locator('summary', has_text='Contraseña y borrado').scroll_into_view_if_needed(); await p.click('#clDel'); check('borrar la clase pide confirmación', await ev("SES!==null")); await p.click('#clDel'); await h.esp("SES===null"); check('clase borrada', await ev("Object.keys(TP.clases).length===0"))
        await p.set_input_files('#clImp', str(TMP/'clase2.json')); await p.wait_for_selector('#fAb'); await p.fill('#paA', PASS); await p.click('#fAb button'); await h.esp("$('pfE').textContent.includes('no es correcta')"); await p.fill('#paA', 'cuatro perros azules'); await p.click('#fAb button'); await p.wait_for_selector('.ex-cl'); check('clase traída de otra copia: entregas y notas intactas', await ev("orden().length") == 5)
        await ev("_ultima=Date.now()-16*6e4"); await h.esp("SES===null", 80); check('se bloquea por inactividad', 'inactividad' in await txt('#pfE'))
        # copia de seguridad del estudiante y enlace al abrir
        await ev("go(6)"); await p.set_input_files('#cpC', str(TMP/'copia.json')); await h.esp("$('cpE').textContent.includes('restaurada')"); check('copia del estudiante restaurada', await ev("S.ev.length>40&&cadenaOk(S.ev)")); await ev("S.clase=null;guardaYa()"); await p.goto((ROOT/'index.html').as_uri() + '#clase=' + url.split('#clase=')[1]); await p.reload(); await p.wait_for_timeout(700); check('abrir el enlace une a la clase y limpia la dirección', await ev("S.clase&&S.clase.nombre==='Grupo 1578'&&!location.hash"), await ev("JSON.stringify([S.clase&&S.clase.nombre,location.hash.slice(0,20),S.ev.length])") + ' ' + str(h.errors[-3:]))
        # idiomas + accesibilidad
        await p.add_script_tag(content=AXE) if False else await ev(AXE)
        for l, pal in (('es', 'Estudiantes'), ('en', 'Students'), ('pt', 'Estudantes')):
            await h.idioma(l); await ev("S.sim={sem:'q',i:1,r:{0:1},t0:1,fin:false};if(!S.prog.med.length)S.prog.med=[{f:'ext',i:'sub'}];S.pb=null;S.pt=null"); mal = []
            for s in list(range(9)) + ['simfin', 'demo', 'ficha']:
                if s == 'simfin': await ev("S.sim.fin=true;go(4)")
                elif s == 'demo': await ev("abreDemo();go(8)"); check(f'panel en {l}', pal in await txt('#pfBox')); await ev("$$('details').forEach(d=>d.open=true)")
                elif s == 'ficha': await ev("abreFicha('demo0');$$('details').forEach(d=>d.open=true)")
                else: await ev(f"SES=null;go({s})")
                await p.wait_for_timeout(420); r = await ev("axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}).then(r=>r.violations.map(v=>v.id+': '+v.nodes.slice(0,3).map(n=>n.target.join(' ')+' '+(n.any[0]?.message||'').slice(0,120)).join(' | ')))"); mal += [f'{s}: {q}' for q in r]
                if l != 'es' and s != 0: 
                    t = await ev("document.querySelector('.screen.on').innerText"); q = [w for w in ('¿', ' los ', 'ñ') if w in t.replace('POLÍTICA', '')]; 
                    if l == 'en' and q and s not in (3, 4, 6, 7, 'simfin', 'demo', 'ficha'): mal.append(f'{s}: español en {l}: {q} ' + t[max(0, t.find(q[0])-30):t.find(q[0])+40])
            check(f'axe A/AA sin infracciones en {l} (12 vistas)', not mal, '\n   '.join(mal[:12])); await ev("SES=null;FICHA=null;S.sim=null")
            for s in list(range(9)) + ['demo', 'ficha']:
                a = f"setLang('{l}');" + ("abreDemo();go(8)" if s == 'demo' else "abreDemo();FICHA='demo0';go(8)" if s == 'ficha' else "S.sim={sem:'q',i:1,r:{},t0:1};S.prog.med=[{f:'ext',i:'imp'}];go(%s)" % s)
                if await h.desborde_movil(a): check(f'móvil {l} {s}', False, 'desborde')
            check(f'móvil sin desborde en {l}', True)
        await h.idioma('es'); check('idioma persiste', await ev("localStorage.getItem(APP+'_lang')") == 'es')
        # sin red
        await h.ctx.set_offline(True); await ev("go(2)"); await p.select_option('#selP', 'eq'); await p.fill('#inP', await ev("num(problema(S.pb.id,S.pb.sem).v)")); await p.click('#cf2'); await p.click('#pbOk'); check('sin red: se practica igual', 'Correcto' in await txt('#pbBox')); await h.ctx.set_offline(False)
        check('sin errores de página', h.errors == [], h.errors)
        # móvil y gama baja
        ctx = await h.browser.new_context(viewport={'width': 390, 'height': 800}, device_scale_factor=2, is_mobile=True, has_touch=True); await ctx.route('**/*', h._route); m = await ctx.new_page(); cdp = await ctx.new_cdp_session(m); await cdp.send('Emulation.setCPUThrottlingRate', {'rate': 4}); await m.goto((ROOT/'index.html').as_uri()); await m.wait_for_selector('#cardGuia .ex-us', state='attached'); t = await m.evaluate("performance.now()"); check(f'primera pantalla útil con CPU ×4: {t/1000:.1f} s', t < 3000); await cdp.send('Emulation.setCPUThrottlingRate', {'rate': 1})
        for n, a in (('m_inicio', 'go(0)'), ('m_lab', "S.lab.id='pig';go(1)"), ('m_prob', 'go(2)'), ('m_ent', 'go(6)'), ('m_panel', 'abreDemo();go(8)'), ('m_ficha', "abreFicha('demo5')")): await m.evaluate(a); await m.wait_for_timeout(500); await m.screenshot(path=str(CAP/f'{n}.png'), full_page=True)
    print(f'\n{sum(res)}/{len(res)}'); return all(res)
if __name__ == '__main__': sys.exit(0 if asyncio.run(main()) else 1)
