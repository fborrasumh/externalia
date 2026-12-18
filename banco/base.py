"""Formato del banco. C(): pregunta conceptual. N(): pregunta de cálculo; chk es el resultado calculado por Python, que debe coincidir con la opción correcta.
La opción correcta va SIEMPRE primero; la app las baraja."""
import re
Q = []
def _n(s):
    m = re.search(r'[−-]?\d[\d.]*(?:,\d+)?', s)
    if not m: return None
    x = m.group(0).replace('−', '-')
    x = re.sub(r'\.(?=\d{3}(?!\d))', '', x).replace(',', '.')
    return float(x)
def C(q, ok, d1, d2, d3, x): Q.append(dict(q=q, o=[ok, d1, d2, d3], x=x, chk=None))
def N(q, ok, d1, d2, d3, x, chk):
    v = _n(ok); assert v is not None and abs(v - chk) <= max(abs(chk) * .005, .006), f'CÁLCULO: «{ok}» frente a {chk} en: {q[:90]}'
    for d in (d1, d2, d3):
        w = _n(d)
        if w is not None: assert abs(w - chk) > max(abs(chk) * .001, .004), f'DISTRACTOR igual a la solución: «{d}» en: {q[:90]}'
    Q.append(dict(q=q, o=[ok, d1, d2, d3], x=x, chk=chk))
