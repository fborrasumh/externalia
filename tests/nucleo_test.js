/* Lógica pura y cifrado en Node:  node tests/nucleo_test.js */
const fs = require('fs'), vm = require('vm'), path = require('path'), src = path.join(__dirname, '..');
globalThis.LANG = 'es'; globalThis.locale = () => ({es: 'es-ES', en: 'en-GB', pt: 'pt-PT'}[LANG]); globalThis.window = {addEventListener() {}, crypto}; globalThis.APP = 'externalia'; globalThis.location = {protocol: 'file:'}; globalThis.document = {getElementById() {}, querySelectorAll: () => []};
const lee = f => fs.readFileSync(path.join(src, f), 'utf8');
vm.runInThisContext([lee('forja/js/00-utils.js'), lee('src/curriculum.js'), lee('src/temas.js'), lee('src/banco.js'), lee('src/nucleo.js'), lee('src/cripto.js')].join('\n').replace('"use strict";', '') + ';Object.assign(globalThis,{TEMAS,porTema,temaDe,BANCO,UNIDADES,GEN,TIPOS,LABS,GUIA,CRIT0,FALLOS,INSTR,ENCAJE,num,vanDe,aciertaP,errorTipico,aciertaLab,parLab,cadenaOk,itemDe,VBANCO,DIA,enlaceDe,fichaDe,deb64,baraja,ITER,_td,canon})');
let mal = 0; const ok = (n, c, x = '') => { if (!c) mal++; console.log(c ? '✓' : '✕', n, x); };
/* banco */
ok('banco: 500 preguntas, nueve temas y tres unidades, 4 opciones en español', BANCO.length === 500 && TEMAS.length === 9 && TEMAS.every(t => BANCO.filter(x => x.tema === t.id && x.u === t.u).length >= 45) && UNIDADES.every(u => BANCO.filter(x => x.u === u.u).length >= 150) && BANCO.every(x => x.o.length === 4 && [x.q, x.x, ...x.o].every(a => a.length === 1 && a[0].trim())));
ok('banco: ids y enunciados únicos, opciones distintas', new Set(BANCO.map(x => x.id)).size === 500 && new Set(BANCO.map(x => x.q[0])).size === 500 && BANCO.every(x => new Set(x.o.map(o => o[0])).size === 4));
const larga = BANCO.filter(x => x.o[0][0].length > Math.max(...x.o.slice(1).map(o => o[0].length))).length, destaca = BANCO.filter(x => x.o[0][0].length >= 1.3 * Math.max(...x.o.slice(1).map(o => o[0].length))).length; ok('banco: la correcta no destaca por ser la más larga', larga <= 250 && destaca === 0, `${larga}/500, ${destaca} muy largas`);
ok('temas: apuntes con contenido y cierre de ideas clave', TEMAS.every(t => t.md.length > 2000 && /Ideas que hay que dominar/.test(t.md)));
{ const pt = porTema([{k: 't', id: 't2_001', ok: false}, {k: 't', id: 't2_001', ok: true}, {k: 't', id: 't2_002', ok: false}]); ok('porTema: cuenta el último intento', pt[1].n === 2 && pt[1].p === .5 && pt[0].n === 0, JSON.stringify(pt[1])); }
ok('números: coma, punto, millares y signo', [['1.200.000', 1.2e6], ['12.345,5', 12345.5], ['12,345.5', 12345.5], ['−3,5', -3.5], ['0.25', .25], ['1.250', 1.25], ['abc', NaN], ['', NaN]].every(([a, b]) => Object.is(numero(a), b)) && leeNum('1.250', 1300) === 1250 && leeNum('1.250', 1.2) === 1.25);
/* problemas: oráculo independiente por búsqueda numérica a partir del enunciado */
const ns = s => (s.match(/\d+(?:[.,]\d+)*/g) || []).map(x => +x.replace(/\.(?=\d{3})/g, '').replace(',', '.'));
const raiz = (f, a, b) => { for (let i = 0; i < 200; i++) { const m = (a + b) / 2; f(a) * f(m) <= 0 ? b = m : a = m; } return (a + b) / 2; }, int = (f, a, b, n = 4000) => { let s = 0, h = (b - a) / n; for (let i = 0; i < n; i++) s += f(a + (i + .5) * h); return s * h; }, argm = (f, a, b) => { for (let i = 0; i < 300; i++) { const x = a + (b - a) / 3, y = b - (b - a) / 3; f(x) < f(y) ? b = y : a = x; } return (a + b) / 2; };
const OR = {
  eq: q => { const [a, b, c, d] = ns(q); return raiz(P => a - b * P - c - d * P, 0, 1e3); },
  el: q => { const [a, b, P] = ns(q), Q = p => a - b * p, h = 1e-5; return Math.abs((Q(P + h) - Q(P - h)) / (2 * h) * P / Q(P)); },
  ec: q => { const [a, b, P] = ns(q); return int(p => a - b * p, P, a / b); },
  be: q => { const n = ns(q.replace('+ q²', '+ 1q²').replace(/q²/, 'q')), [F, c, d, P] = n; const B = x => P * x - F - c * x - d * x * x; return B(argm(x => -B(x), 0, 1e3)); },
  os: q => { const [A, b, c, d, e] = ns(q), W = Q => int(x => A - b * x - c - d * x - e, 0, Q, 200); return argm(Q => -W(Q), 0, 200); },
  pe: q => { const [Qm, Qs, e] = ns(q); return int(x => e * (x - Qs) / (Qm - Qs), Qs, Qm); },
  cv: q => { const [al, be, N, C] = ns(q); return N * int(c => al - be * c, C, al / be); },
  vc: q => { const n = ns(q), [n0, , n1, x1, n2, x2] = n, H = n.at(-1); let s = 0; for (let i = 0; i < n1; i++) s += x1; for (let i = 0; i < n2; i++) s += x2; return s / (n0 + n1 + n2) * H; },
  va: q => { const [I, B, n, r] = ns(q); let s = -I, k = 1; for (let i = 0; i < n; i++) { k /= 1 + r / 100; s += B * k; } return s; },
  ip: q => { const n = ns(q.replace('CMgE = Q', 'CMgE = 1Q')), [A, b, c, d, g] = n, Q = argm(Q => -int(x => A - b * x - c - d * x - g * x, 0, Q, 200), 0, 300); return g * Q; },
  mc: q => { const [R, a, b] = ns(q); return argm(x => a * x * x / 2 + b * (R - x) ** 2 / 2, 0, R); },
  ah: q => { const [a, b, R] = ns(q), C = x => a * x * x / 2 + b * (R - x) ** 2 / 2; return C(R / 2) - C(argm(C, 0, R)); },
  ri: q => { const n = ns(q.replace('es x €', 'es 1x €')), [E, a, t] = n, C = x => a * x * x / 2 + t * (E - x); return C(argm(C, 0, E)); }
};
for (const id of TIPOS) {
  let peor = 0, gr = 0, tip = 0, neg = 0, dist = 0; const vs = new Set();
  for (let i = 0; i < 300; i++) { LANG = 'es'; const g = problema(id, 's' + i), o = OR[id](g.q()); peor = Math.max(peor, Math.abs(o - g.v) / Math.max(1, Math.abs(g.v))); vs.add(g.q()); if (!aciertaP(g, num(g.v, 2).replace('−', '-'))) gr++; g.mal.forEach((m, k) => { if (aciertaP(g, String(m[0]))) tip++; const e = errorTipico(g, String(m[0])); if (e < 0) tip++; }); if (g.v <= 0 && id !== 'va' && id !== 'be') neg++; if (testDe(id, 's' + i).o.length !== 4) dist++;
    for (const l of ['es', 'en', 'pt']) { LANG = l; const s = g.q() + g.pasos() + g.mal.map(m => m[1]()).join(); if (/undefined|NaN|null/.test(s)) gr++; } }
  LANG = 'es'; ok(`${id}: solución = oráculo numérico en 300 variantes (${vs.size} distintas)`, peor < 2e-3 && !gr && !tip && !neg && !dist, `error máx ${peor.toExponential(1)} ${[gr, tip, neg, dist]}`);
}
/* laboratorio */
for (const id of Object.keys(LABS)) { let m = 0; for (let i = 0; i < 300; i++) { const l = LABS[id], p = parLab(id, 'z' + i), c = l.ctl(p), o = l.opt(p), x = +(Math.round((o - c.min) / c.step) * c.step + c.min).toFixed(4); if (!(o > c.min && o < c.max) || Math.abs(o - c.ini) < l.tol || !aciertaLab(id, 'z' + i, {pred: l.pred(p), x}) || aciertaLab(id, 'z' + i, {pred: l.pred(p), x: c.ini}) || aciertaLab(id, 'z' + i, {pred: (l.pred(p) + 1) % 3, x})) m++; } ok(`laboratorio ${id}: reto alcanzable y no resuelto de salida (300)`, m === 0, m); }
{ const p = parLab('van', 'q'); ok('TIR: el VAN cambia de signo', vanDe(p, p.t - .1) > 0 && vanDe(p, p.t + .1) < 0); }
/* simulacro */
{ const e = examen('A'), r = {}, m = {}; e.forEach((q, i) => { r[i] = q.k === 'g' ? String(problema(q.id, q.sem).v) : 0; m[i] = q.k === 'g' ? '0' : 1; });
  ok('simulacro: 20 + 10 + 4, sin repetidos, determinista', e.filter(q => q.k === 't').length === 20 && e.filter(q => q.k === 'm').length === 10 && e.filter(q => q.k === 'g').length === 4 && new Set(e.filter(q => q.k === 't').map(q => q.id)).size === 20 && canon(e) === canon(examen('A')));
  ok('simulacro: todo bien = 5; todo mal = 0 (−0,75 antes del suelo); en blanco = 0', Math.abs(notaExamen('A', r).total - 5) < 1e-9 && notaExamen('A', m).total === 0 && Math.abs(notaExamen('A', m).t + .5) < 1e-9 && notaExamen('A', {}).total === 0); }
/* calculadora de la guía */
{ const lleno = GUIA.practicas.map(() => [10, false]), t = GUIA.practicas.map(() => [10, true]); ok('guía: 5+3+2 = 10; tarde −30 %; mínimo de 2 en el examen; máximo de A y B', Math.abs(notaGuia(5, lleno, 10).final - 10) < 1e-9 && Math.abs(notaGuia(5, t, 10).P - 2.1) < 1e-9 && notaGuia(1.9, lleno, 10).final === 3.8 && notaGuia(4, GUIA.practicas.map(() => [0, false]), 0).final === 8); }
ok('encaje completo entre fallos e instrumentos', Object.keys(FALLOS).every(f => Object.keys(INSTR).every(i => ENCAJE[f][i] >= 0)));
/* evaluación de una entrega */
const ev = []; let tt = 1e12; const A = e => anade(ev, {t: tt += 4e5, ms: 9000, ...e});
BANCO.forEach(x => A({k: 't', id: x.id, u: x.u, r: 0, ok: true})); TIPOS.forEach(id => [1, 2].forEach(s => A({k: 'g', id, u: GEN[id].u, sem: 'x' + s, r: String(problema(id, 'x' + s).v), ok: true}))); Object.keys(LABS).forEach(id => A({k: 'l', id, u: LABS[id].u, sem: 'k', r: {pred: LABS[id].pred(parLab(id, 'k')), x: LABS[id].opt(parLab(id, 'k'))}, ok: true}));
{ const r = {}; examen('E').forEach((q, i) => r[i] = q.k === 'g' ? String(problema(q.id, q.sem).v) : 0); A({k: 'x', id: 'sim', sem: 'E', r, ok: notaExamen('E', r).total}); }
const ent = {eventos: ev, banco: VBANCO()}, e1 = evalua(ent); ok('entrega perfecta: 10 y sin avisos de manipulación', e1.nota === 10 && !e1.av.some(a => ['dif', 'cad', 'rep', 'desc', 'ver'].includes(a[0])), JSON.stringify(e1.av));
const cop = f => { const c = JSON.parse(JSON.stringify(ent)); f(c); return evalua(c); };
ok('falsear «ok» no cambia la nota y se detecta', (() => { const c = cop(c => { c.eventos.filter(e => e.k === 'g').forEach(e => { e.r = '0'; }); }); return c.p.g === 0 && c.av.some(a => a[0] === 'dif' && a[1] === 26) && c.av.some(a => a[0] === 'cad'); })());
ok('falsear la nota del simulacro no sirve', cop(c => { const x = c.eventos.find(e => e.k === 'x'); x.r = {}; x.ok = 5; }).p.x === 0);
ok('repetir la misma variante solo cuenta una vez', cop(c => { c.eventos.push({...c.eventos.find(e => e.k === 'g')}); }).av.some(a => a[0] === 'rep'));
ok('entrega vacía = 0', evalua({eventos: []}).nota === 0); ok('datos raros no rompen la evaluación', evalua({eventos: [{k: 'g', id: 'nada'}, {k: 't', id: '9z'}, {k: 'l', id: 'mer', sem: 'a', r: null}, {k: 'x', id: 'sim', sem: 'q'}, {}]}).nota === 0);
{ const c = {...CRIT0, w: {...CRIT0.w, e: 20}}; ok('programa con peso: sin rúbrica no hay nota; con rúbrica, sí', evalua(ent, c).nota === null && evalua(ent, c, [1, 1, 1, 1, 1]).nota === 9.2, evalua(ent, c, [1, 1, 1, 1, 1]).nota); }
/* ruta adaptativa */
{ const pool = BANCO.map(x => ({id: x.id, u: x.u})); ok('mismos eventos → misma ruta', canon(elige(pool, {}, ev.slice(0, 7), 5e12)) === canon(elige(pool, {}, ev.slice(0, 7), 5e12))); }
{ const g = problema('ip', 'f1'), q = g.q(), f = sinFugas(`Buen planteamiento. El impuesto es ${num(g.v)} €. ¿Qué cantidad usas?`, [g.v], q); ok('filtro del tutor quita la solución', f.quitadas === 1 && !f.texto.includes(num(g.v) + ' €') && f.texto.includes('¿Qué cantidad')); }
/* cifrado */
(async () => {
  const c = await creaClase('Grupo A', 'correcta-caballo-9'), s = await abreClase(c, 'correcta-caballo-9'), f = await leeFicha(fichaDe(c)), e = await cifraEntrega(f, ent);
  ok('la entrega cifrada se abre con la contraseña', canon(await descifraEntrega(s, c.id, e)) === canon(ent));
  ok('el fichero no contiene nada legible', !/eventos|externalia-progreso|"t":/.test(JSON.stringify(e)));
  ok('contraseña errónea: error', await abreClase(c, 'otra-clave-123').then(() => false, () => true));
  ok('la copia de la clase no contiene la clave privada ni la contraseña', !/"kty"|caballo/.test(JSON.stringify(c)) && !('priv' in c));
  ok('entrega alterada: error', await descifraEntrega(s, c.id, {...e, d: e.d.slice(0, 50) + (e.d[50] === 'A' ? 'B' : 'A') + e.d.slice(51)}).then(() => false, () => true));
  const c2 = await creaClase('Grupo B', 'correcta-caballo-9'); ok('otra clase no puede abrirla', await abreClase(c2, 'correcta-caballo-9').then(x => descifraEntrega(x, c2.id, e)).then(() => false, () => true));
  const n = {...c, ...(await conPass(c.id, s.sec, 'nueva-clave-456'))}; ok('cambiar la contraseña conserva las entregas', canon(await descifraEntrega(await abreClase(n, 'nueva-clave-456'), c.id, e)) === canon(ent) && await abreClase(n, 'correcta-caballo-9').then(() => false, () => true));
  const h = enlaceDe(c).split('#clase=')[1]; ok('el enlace de clase se lee y da el mismo id', (await leeFicha(JSON.parse(_td.decode(deb64(h))))).id === c.id); ok('ficha manipulada: error', await leeFicha({...fichaDe(c), id: 'xxxxxxxxxx'}).then(() => false, () => true));
  console.log(mal ? `\n${mal} FALLOS` : '\nTodo correcto'); process.exit(mal ? 1 : 0);
})();
