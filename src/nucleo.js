/* ══ ExternalIA · núcleo. Lógica pura y determinista por semilla: sin interfaz y sin red. Se prueba en Node.
   La misma función que corrige al estudiante vuelve a corregir en el panel del profesorado. ══ */
const _il = () => ({es: 0, en: 1, pt: 2}[LANG] ?? 0);
const T = (...a) => a[_il()] ?? a[0];        // T('español', 'English', 'português')
const L = a => a[_il()] ?? a[0];
const num = (x, d = 2) => (Math.abs(x) < 5e-10 ? 0 : x).toLocaleString(locale(), {maximumFractionDigits: d, useGrouping: Math.abs(x) >= 10000}).replace('-', '−');
function hashSem(s) { let h = 2166136261; for (const c of String(s)) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } h ^= h >>> 15; h = Math.imul(h, 2246822507); return (h ^ (h >>> 13)) >>> 0; }
function azar(semilla) {   // mulberry32
  let a = hashSem(semilla);
  const u = () => { a = (a + 0x6D2B79F5) | 0; let x = Math.imul(a ^ (a >>> 15), 1 | a); x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x; return ((x ^ (x >>> 14)) >>> 0) / 4294967296; };
  return {u, ent: (a, b) => a + Math.floor(u() * (b - a + 1)), de: l => l[Math.floor(u() * l.length)]};
}
const baraja = (n, sem) => { const r = azar(sem), a = Array.from({length: n}, (_, i) => i); for (let i = n - 1; i > 0; i--) { const j = r.ent(0, i); [a[i], a[j]] = [a[j], a[i]]; } return a; };
/* número escrito por una persona: coma o punto decimal, signo menos tipográfico y separadores de millar; «1.250» vale mil doscientos cincuenta solo si el resultado es de ese tamaño */
const _limpia = s => String(s ?? '').trim().replace(/[\s\u00a0]/g, '').replace(/[−–]/g, '-');
function numero(s) { s = _limpia(s); const m = s.match(/^([-+]?[1-9]\d{0,2})(([.,])\d{3}(?:\3\d{3})+|([.,])\d{3}(?=(?!\4)[.,]))([.,]\d+)?$/); if (m) return parseFloat(m[1] + m[2].replace(/[.,]/g, '') + (m[5] || '').replace(',', '.')); s = s.replace(',', '.'); return /^[-+]?\d*\.?\d+$/.test(s) ? parseFloat(s) : NaN; }
const leeNum = (s, v) => numero(s) * (Math.abs(v) >= 1000 && /^[-+]?[1-9]\d{0,2}[.,]\d{3}$/.test(_limpia(s)) ? 1000 : 1);
const cerca = (a, b, tol = .01) => Math.abs(a - b) <= Math.max(Math.abs(b) * tol, 1e-9);

/* ══ PROBLEMAS. Cada tipo devuelve {v, un, q(), pasos(), mal:[[valor, mensaje()]]}; la solución y los errores típicos los calcula el código. ══ */
const TON = () => T('toneladas', 'tonnes', 'toneladas');
const GEN = {
  eq: {u: 1, n: ['Precio de equilibrio', 'Equilibrium price', 'Preço de equilíbrio'], ay: ['¿Qué condición cumplen la cantidad demandada y la ofrecida en el equilibrio?', 'What condition do quantity demanded and quantity supplied meet in equilibrium?', 'Que condição cumprem a quantidade procurada e a oferecida no equilíbrio?'], f(r) {
    const P = r.ent(4, 20), b = r.ent(3, 9), d = r.ent(1, b - 1), Q = d * P + r.ent(5, 40), a = Q + b * P, c = Q - d * P;
    return {v: P, un: '€/kg', q: () => T(`La demanda de tomate ecológico es Qd = ${a} − ${b}P y la oferta, Qs = ${c} + ${d}P (Q en miles de kg, P en €/kg). ¿Cuál es el precio de equilibrio?`, `Demand for organic tomatoes is Qd = ${a} − ${b}P and supply is Qs = ${c} + ${d}P (Q in thousands of kg, P in €/kg). What is the equilibrium price?`, `A procura de tomate biológico é Qd = ${a} − ${b}P e a oferta, Qs = ${c} + ${d}P (Q em milhares de kg, P em €/kg). Qual é o preço de equilíbrio?`),
      pasos: () => `${a} − ${b}P = ${c} + ${d}P → P = (${a} − ${c}) / (${b} + ${d}) = ${num(P)}`,
      mal: [[Q, () => T('Esa es la cantidad de equilibrio. Te piden el precio.', 'That is the equilibrium quantity. You are asked for the price.', 'Essa é a quantidade de equilíbrio. Pede-se o preço.')], [(a - c) / (b - d), () => T('Has restado las pendientes: al pasar −bP al otro lado, se suman.', 'You subtracted the slopes: when −bP moves across, they add up.', 'Subtraiu os declives: ao passar −bP para o outro lado, somam-se.')], [(a + c) / (b + d), () => T('Has sumado las ordenadas: la constante de la oferta se resta.', 'You added the intercepts: the supply constant is subtracted.', 'Somou as ordenadas: a constante da oferta subtrai-se.')]]}; }},
  el: {u: 1, n: ['Elasticidad-precio', 'Price elasticity', 'Elasticidade-preço'], ay: ['La elasticidad no es la pendiente: ¿por qué cociente hay que multiplicarla?', 'Elasticity is not the slope: which ratio must you multiply it by?', 'A elasticidade não é o declive: por que quociente é preciso multiplicá-lo?'], f(r) {
    const b = r.ent(2, 8), P = r.ent(3, 15), Q = r.ent(2, 12) * 10, a = Q + b * P, v = b * P / Q;
    return {v, un: '', q: () => T(`La demanda de agua de riego es Q = ${a} − ${b}P. Calcula la elasticidad-precio en valor absoluto cuando P = ${P} (dos decimales o más).`, `Demand for irrigation water is Q = ${a} − ${b}P. Calculate the price elasticity in absolute value when P = ${P} (two decimals or more).`, `A procura de água de rega é Q = ${a} − ${b}P. Calcule a elasticidade-preço em valor absoluto quando P = ${P} (duas casas decimais ou mais).`),
      pasos: () => `Q = ${a} − ${b}·${P} = ${Q} → |E| = ${b} · ${P} / ${Q} = ${num(v, 3)}`, abs: Math.max(.0051, v * .02),
      mal: [[b, () => T('Esa es la pendiente. Falta multiplicar por P/Q.', 'That is the slope. Multiply it by P/Q.', 'Esse é o declive. Falta multiplicar por P/Q.')], [b * Q / P, () => T('Has invertido el cociente: es P/Q, no Q/P.', 'You inverted the ratio: it is P/Q, not Q/P.', 'Inverteu o quociente: é P/Q, não Q/P.')], [b * P / a, () => T('Has dividido por la ordenada en el origen, no por la cantidad a ese precio.', 'You divided by the intercept, not by the quantity at that price.', 'Dividiu pela ordenada na origem, não pela quantidade a esse preço.')]]}; }},
  ec: {u: 1, n: ['Excedente del consumidor', 'Consumer surplus', 'Excedente do consumidor'], ay: ['Dibuja la demanda: ¿qué triángulo queda por encima del precio?', 'Draw the demand curve: which triangle lies above the price?', 'Desenhe a procura: que triângulo fica acima do preço?'], f(r) {
    const b = r.ent(2, 6), k = r.ent(4, 14), P = r.ent(3, 12), Q = b * k, a = b * (P + k), v = Q * k / 2;
    return {v, un: '€', q: () => T(`La demanda de visitas guiadas a una reserva es Q = ${a} − ${b}P. Si el precio es ${P} €, ¿cuál es el excedente del consumidor?`, `Demand for guided visits to a reserve is Q = ${a} − ${b}P. If the price is €${P}, what is the consumer surplus?`, `A procura de visitas guiadas a uma reserva é Q = ${a} − ${b}P. Se o preço for ${P} €, qual é o excedente do consumidor?`),
      pasos: () => `${T('Precio máximo', 'Maximum price', 'Preço máximo')} = ${a}/${b} = ${num(P + k)}; Q = ${Q} → ½ · (${num(P + k)} − ${P}) · ${Q} = ${num(v)}`,
      mal: [[Q * k, () => T('Falta el ½: el excedente es un triángulo, no un rectángulo.', 'The ½ is missing: the surplus is a triangle, not a rectangle.', 'Falta o ½: o excedente é um triângulo, não um retângulo.')], [P * Q, () => T('Eso es el gasto (precio × cantidad), no el excedente.', 'That is spending (price × quantity), not surplus.', 'Isso é a despesa (preço × quantidade), não o excedente.')], [(a - P) * Q / 2, () => T('Has usado la ordenada de Q como precio máximo: el precio que anula la demanda es a/b.', 'You used the Q intercept as the maximum price: the price at which demand is zero is a/b.', 'Usou a ordenada de Q como preço máximo: o preço que anula a procura é a/b.')]]}; }},
  be: {u: 1, n: ['Beneficio en competencia', 'Profit under competition', 'Lucro em concorrência'], ay: ['Primero halla la cantidad con P = CMg. ¿Cuál es la derivada del coste total?', 'First find quantity using P = MC. What is the derivative of total cost?', 'Primeiro encontre a quantidade com P = CMg. Qual é a derivada do custo total?'], f(r) {
    const d = r.ent(1, 4), q = r.ent(8, 20), c = r.ent(2, 12), P = c + 2 * d * q, F = r.ent(1, 5) * 10, v = d * q * q - F;
    return {v, un: '€', q: () => T(`Una planta de compost competitiva tiene CT = ${F} + ${c}q + ${d === 1 ? '' : d}q² (euros) y vende a ${P} € la tonelada. ¿Cuál es su beneficio máximo?`, `A competitive composting plant has TC = ${F} + ${c}q + ${d === 1 ? '' : d}q² (euros) and sells at €${P} per tonne. What is its maximum profit?`, `Uma central de compostagem concorrencial tem CT = ${F} + ${c}q + ${d === 1 ? '' : d}q² (euros) e vende a ${P} € a tonelada. Qual é o seu lucro máximo?`),
      pasos: () => `${P} = ${c} + ${2 * d}q → q = ${q}; ${P}·${q} − (${F} + ${c}·${q} + ${d}·${q}²) = ${num(v)}`,
      mal: [[v + F, () => T('Has olvidado restar el coste fijo.', 'You forgot to subtract the fixed cost.', 'Esqueceu-se de subtrair o custo fixo.')], [P * q, () => T('Eso es el ingreso total. Falta restar los costes.', 'That is total revenue. Subtract the costs.', 'Isso é a receita total. Falta subtrair os custos.')], [q, () => T('Esa es la cantidad óptima. Te piden el beneficio.', 'That is the optimal quantity. You are asked for profit.', 'Essa é a quantidade ótima. Pede-se o lucro.')]]}; }},
  os: {u: 2, n: ['Óptimo social', 'Social optimum', 'Ótimo social'], ay: ['¿Qué coste ignora la empresa y cómo se suma al coste marginal privado?', 'Which cost does the firm ignore, and how is it added to private marginal cost?', 'Que custo ignora a empresa e como se soma ao custo marginal privado?'], f(r) {
    const b = r.ent(1, 4), d = r.ent(1, 4), k = r.ent(3, 10), Qs = k + r.ent(4, 25), c = r.ent(4, 20), e = (b + d) * k, Qm = Qs + k, A = c + (b + d) * Qm;
    return {v: Qs, un: TON, q: () => T(`Una industria papelera tiene demanda P = ${A} − ${b}Q y coste marginal privado CMgP = ${c} + ${d}Q. Cada tonelada causa un daño externo de ${e} €. ¿Cuántas toneladas son socialmente óptimas?`, `A paper industry has demand P = ${A} − ${b}Q and private marginal cost PMC = ${c} + ${d}Q. Each tonne causes external damage of €${e}. How many tonnes are socially optimal?`, `Uma indústria de papel tem procura P = ${A} − ${b}Q e custo marginal privado CMgP = ${c} + ${d}Q. Cada tonelada causa um dano externo de ${e} €. Quantas toneladas são socialmente ótimas?`),
      pasos: () => `${A} − ${b}Q = ${c} + ${d}Q + ${e} → Q = (${A} − ${c} − ${e}) / (${b} + ${d}) = ${num(Qs)}`,
      mal: [[Qm, () => T('Esa es la cantidad de mercado: falta sumar el coste externo.', 'That is the market quantity: add the external cost.', 'Essa é a quantidade de mercado: falta somar o custo externo.')], [Qm + k, () => T('Has restado el daño en lugar de sumarlo al coste.', 'You subtracted the damage instead of adding it to cost.', 'Subtraiu o dano em vez de o somar ao custo.')], [Qs * (b + d), () => T('Falta dividir por la suma de las pendientes.', 'You still need to divide by the sum of the slopes.', 'Falta dividir pela soma dos declives.')]]}; }},
  pe: {u: 2, n: ['Pérdida de eficiencia', 'Deadweight loss', 'Perda de eficiência'], ay: ['Entre la cantidad óptima y la de mercado, ¿cuánto supera el coste social al beneficio en cada extremo?', 'Between the optimal and market quantities, by how much does social cost exceed benefit at each end?', 'Entre a quantidade ótima e a de mercado, quanto supera o custo social o benefício em cada extremo?'], f(r) {
    const s = r.ent(2, 8), k = r.ent(2, 9) * 2, Qs = k + r.ent(3, 30), e = s * k, v = e * k / 2;
    return {v, un: '€', q: () => T(`Sin regulación, un sector produce ${Qs + k} t; el óptimo social es ${Qs} t. La demanda y los costes marginales son lineales y el daño externo es de ${e} € por tonelada. ¿Cuánto vale la pérdida de eficiencia?`, `Unregulated, a sector produces ${Qs + k} t; the social optimum is ${Qs} t. Demand and marginal costs are linear and external damage is €${e} per tonne. How large is the deadweight loss?`, `Sem regulação, um setor produz ${Qs + k} t; o ótimo social é ${Qs} t. A procura e os custos marginais são lineares e o dano externo é de ${e} € por tonelada. Quanto vale a perda de eficiência?`),
      pasos: () => `½ · ${e} · (${Qs + k} − ${Qs}) = ${num(v)}`,
      mal: [[e * k, () => T('Falta el ½: la diferencia crece desde 0 en el óptimo hasta el daño completo en el mercado.', 'The ½ is missing: the gap grows from 0 at the optimum to the full damage at the market quantity.', 'Falta o ½: a diferença cresce de 0 no ótimo até ao dano completo no mercado.')], [e * (Qs + k), () => T('Ese es el daño externo total, no la pérdida de eficiencia.', 'That is total external damage, not the deadweight loss.', 'Esse é o dano externo total, não a perda de eficiência.')], [e * Qs, () => T('Eso sería la recaudación de un impuesto óptimo.', 'That would be the revenue of an optimal tax.', 'Isso seria a receita de um imposto ótimo.')]]}; }},
  cv: {u: 2, n: ['Coste de viaje', 'Travel cost', 'Custo de viagem'], ay: ['El coste de viaje hace de precio: calcula las visitas y después el triángulo del excedente.', 'Travel cost acts as the price: work out visits, then the surplus triangle.', 'O custo de viagem atua como preço: calcule as visitas e depois o triângulo do excedente.'], f(r) {
    const be = r.de([.1, .2, .25, .5]), v0 = r.ent(2, 6), C = r.ent(2, 12) * 4, N = r.ent(2, 20) * 100, al = +(v0 + be * C).toFixed(2), ec = v0 * v0 / (2 * be), v = ec * N;
    return {v, un: '€', q: () => T(`Cada visitante de un humedal hace V = ${num(al)} − ${num(be)}C visitas al año, donde C es su coste de viaje en euros. Hay ${N} visitantes con C = ${C} €. ¿Cuál es el valor recreativo anual (excedente total)?`, `Each visitor to a wetland makes V = ${num(al)} − ${num(be)}C visits a year, where C is their travel cost in euros. There are ${N} visitors with C = €${C}. What is the annual recreational value (total surplus)?`, `Cada visitante de uma zona húmida faz V = ${num(al)} − ${num(be)}C visitas por ano, onde C é o seu custo de viagem em euros. Há ${N} visitantes com C = ${C} €. Qual é o valor recreativo anual (excedente total)?`),
      pasos: () => `V = ${num(al)} − ${num(be)}·${C} = ${v0}; ${v0}² / (2·${num(be)}) = ${num(ec)} € → × ${N} = ${num(v)}`,
      mal: [[ec, () => T('Ese es el excedente de un visitante. Falta multiplicar por todos.', 'That is one visitor’s surplus. Multiply by all of them.', 'Esse é o excedente de um visitante. Falta multiplicar por todos.')], [v0 * C * N, () => T('Eso es lo que gastan en viajar, no lo que ganan con la visita.', 'That is what they spend on travel, not what they gain from the visit.', 'Isso é o que gastam em viajar, não o que ganham com a visita.')], [v * 2, () => T('Falta el ½ del triángulo.', 'The ½ of the triangle is missing.', 'Falta o ½ do triângulo.')]]}; }},
  vc: {u: 2, n: ['Valoración contingente', 'Contingent valuation', 'Valoração contingente'], ay: ['¿Qué respuestas entran en la media? Un cero verdadero no es lo mismo que una protesta.', 'Which answers go into the mean? A true zero is not the same as a protest.', 'Que respostas entram na média? Um zero verdadeiro não é o mesmo que um protesto.'], f(r) {
    let n0, n1, n2, np, x1, x2, m; do { n0 = r.ent(2, 8) * 5; n1 = r.ent(4, 14) * 5; n2 = r.ent(2, 10) * 5; np = r.ent(2, 8) * 5; x1 = r.ent(1, 4) * 5; x2 = x1 + r.ent(1, 6) * 5; m = (n1 * x1 + n2 * x2) / (n0 + n1 + n2); } while (Math.abs(m * 4 - Math.round(m * 4)) > 1e-9);
    const H = r.ent(4, 60) * 1000, s = n1 * x1 + n2 * x2, v = m * H;
    return {v, un: '€', q: () => T(`Encuesta sobre la restauración de una laguna: ${n0} personas pagarían 0 € porque no les interesa, ${n1} pagarían ${x1} € y ${n2} pagarían ${x2} €. Otras ${np} dicen 0 € «porque debe pagar quien contamina». En la comarca hay ${num(H)} hogares. ¿Cuál es el valor total, tratando aparte las protestas?`, `Survey on restoring a lagoon: ${n0} people would pay €0 because they are not interested, ${n1} would pay €${x1} and ${n2} would pay €${x2}. Another ${np} say €0 “because the polluter should pay”. The district has ${num(H)} households. What is the total value, setting the protests aside?`, `Inquérito sobre a restauração de uma lagoa: ${n0} pessoas pagariam 0 € porque não lhes interessa, ${n1} pagariam ${x1} € e ${n2} pagariam ${x2} €. Outras ${np} dizem 0 € «porque deve pagar quem polui». Na comarca há ${num(H)} agregados familiares. Qual é o valor total, tratando à parte os protestos?`),
      pasos: () => `(${n0}·0 + ${n1}·${x1} + ${n2}·${x2}) / ${n0 + n1 + n2} = ${num(m)} € → × ${num(H)} = ${num(v)}`,
      mal: [[s / (n1 + n2) * H, () => T('Has quitado los ceros verdaderos: esas personas sí cuentan, y su valor es 0.', 'You removed the true zeros: those people do count, and their value is 0.', 'Retirou os zeros verdadeiros: essas pessoas contam, e o seu valor é 0.')], [s / (n0 + n1 + n2 + np) * H, () => T('Has contado las protestas como ceros verdaderos.', 'You counted the protests as true zeros.', 'Contou os protestos como zeros verdadeiros.')], [m, () => T('Esa es la media por hogar. Falta agregar.', 'That is the mean per household. You still need to aggregate.', 'Essa é a média por agregado. Falta agregar.')]]}; }},
  va: {u: 2, n: ['Valor actual neto', 'Net present value', 'Valor atual líquido'], ay: ['Cada año se divide por (1 + r) elevado a ese año. ¿Qué se hace con la inversión inicial?', 'Divide each year by (1 + r) to the power of that year. What do you do with the initial investment?', 'Cada ano divide-se por (1 + r) elevado a esse ano. O que se faz com o investimento inicial?'], f(r) {
    let In, B, n, i, v; do { n = r.ent(3, 6); i = r.de([.02, .03, .04, .05, .06, .08]); B = r.ent(6, 30) * 5; In = Math.round(B * n * (.6 + .5 * r.u()) / 10) * 10; v = -In + B * (1 - (1 + i) ** -n) / i; } while (Math.abs(v) < In * .04);
    const ri = num(i * 100);
    return {v, un: T('miles de €', 'thousand €', 'milhares de €'), abs: Math.max(.006 * In, .6), q: () => T(`Restaurar un bosque de ribera cuesta ${In} mil € hoy y da beneficios de ${B} mil € al final de cada uno de los ${n} años siguientes. Con una tasa de descuento del ${ri} %, ¿cuál es el VAN, en miles de euros? Si es negativo, escribe el signo.`, `Restoring a riparian forest costs €${In} thousand today and yields benefits of €${B} thousand at the end of each of the next ${n} years. At a discount rate of ${ri}%, what is the NPV, in thousands of euros? If it is negative, write the sign.`, `Restaurar um bosque ribeirinho custa ${In} mil € hoje e dá benefícios de ${B} mil € no fim de cada um dos ${n} anos seguintes. Com uma taxa de desconto de ${ri} %, qual é o VAL, em milhares de euros? Se for negativo, escreva o sinal.`),
      pasos: () => `−${In} + ${Array.from({length: n}, (_, k) => `${B}/${num(1 + i)}${k ? '^' + (k + 1) : ''}`).join(' + ')} = ${num(v, 1)}`,
      mal: [[-In + B * n, () => T('Has sumado los beneficios sin descontarlos.', 'You added the benefits without discounting them.', 'Somou os benefícios sem os descontar.')], [v + In, () => T('Falta restar la inversión inicial.', 'Subtract the initial investment.', 'Falta subtrair o investimento inicial.')], [-In + (v + In) * (1 + i), () => T('Has tratado el primer beneficio como si llegara hoy: llega al final del primer año.', 'You treated the first benefit as if it arrived today: it arrives at the end of year one.', 'Tratou o primeiro benefício como se chegasse hoje: chega no fim do primeiro ano.')]]}; }},
  ip: {u: 3, n: ['Impuesto pigouviano', 'Pigouvian tax', 'Imposto pigouviano'], ay: ['Halla antes la cantidad óptima. ¿En qué cantidad hay que evaluar el coste externo?', 'Find the optimal quantity first. At which quantity must external cost be evaluated?', 'Encontre antes a quantidade ótima. Em que quantidade é preciso avaliar o custo externo?'], f(r) {
    const b = r.ent(1, 3), d = r.ent(1, 3), g = r.ent(1, 4), Q = r.ent(2, 9) * (b + d), c = r.ent(5, 30), A = c + (b + d + g) * Q, Qm = (A - c) / (b + d), v = g * Q, gg = g === 1 ? '' : g;
    return {v, un: T('€/t', '€/t', '€/t'), q: () => T(`Una cementera se enfrenta a P = ${A} − ${b}Q, con CMgP = ${c} + ${d}Q y coste externo marginal CMgE = ${gg}Q. ¿Qué impuesto por tonelada lleva al óptimo social?`, `A cement maker faces P = ${A} − ${b}Q, with PMC = ${c} + ${d}Q and marginal external cost MEC = ${gg}Q. Which tax per tonne leads to the social optimum?`, `Uma cimenteira enfrenta P = ${A} − ${b}Q, com CMgP = ${c} + ${d}Q e custo externo marginal CMgE = ${gg}Q. Que imposto por tonelada leva ao ótimo social?`),
      pasos: () => `${A} − ${b}Q = ${c} + ${d}Q + ${gg}Q → Q* = ${num(Q)}; t = ${g} · ${num(Q)} = ${num(v)}`,
      mal: [[g * Qm, () => T('Has evaluado el coste externo en la cantidad de mercado: hay que hacerlo en el óptimo.', 'You evaluated external cost at the market quantity: it must be at the optimum.', 'Avaliou o custo externo na quantidade de mercado: é preciso fazê-lo no ótimo.')], [Q, () => T('Esa es la cantidad óptima. Falta evaluar ahí el coste externo marginal.', 'That is the optimal quantity. Now evaluate marginal external cost there.', 'Essa é a quantidade ótima. Falta avaliar aí o custo externo marginal.')], [g * Q * Q / 2, () => T('Ese es el daño total en el óptimo, no el marginal.', 'That is total damage at the optimum, not marginal damage.', 'Esse é o dano total no ótimo, não o marginal.')]]}; }},
  mc: {u: 3, n: ['Reparto al mínimo coste', 'Least-cost allocation', 'Repartição ao mínimo custo'], ay: ['¿Qué tienen que cumplir los costes marginales de las dos empresas?', 'What must the two firms’ marginal costs satisfy?', 'O que têm de cumprir os custos marginais das duas empresas?'], f(r) {
    let a, b; do { a = r.ent(1, 9); b = r.ent(1, 9); } while (a === b); const s = r.ent(2, 9), R = (a + b) * s, v = b * s;
    return {v, un: TON, q: () => T(`Dos centrales deben reducir ${R} t entre las dos. Sus costes marginales de reducción son CMg_A = ${a}x y CMg_B = ${b}x. ¿Cuántas toneladas debe reducir A para que el coste total sea mínimo?`, `Two power plants must cut ${R} t between them. Their marginal abatement costs are MC_A = ${a}x and MC_B = ${b}x. How many tonnes should A cut to minimise total cost?`, `Duas centrais devem reduzir ${R} t entre as duas. Os seus custos marginais de redução são CMg_A = ${a}x e CMg_B = ${b}x. Quantas toneladas deve reduzir A para que o custo total seja mínimo?`),
      pasos: () => `${a}x = ${b}(${R} − x) → x = ${b}·${R} / (${a} + ${b}) = ${num(v)}`,
      mal: [[R / 2, () => T('Has repartido a partes iguales: así no se igualan los costes marginales.', 'You split it equally: marginal costs are then not equal.', 'Repartiu em partes iguais: assim não se igualam os custos marginais.')], [a * s, () => T('Lo has asignado al revés: reduce más la que tiene menor coste.', 'You allocated it the wrong way round: the lower-cost plant cuts more.', 'Atribuiu ao contrário: reduz mais a que tem menor custo.')], [v * a, () => T('Ese es el coste marginal común, no las toneladas.', 'That is the common marginal cost, not the tonnes.', 'Esse é o custo marginal comum, não as toneladas.')]]}; }},
  ah: {u: 3, n: ['Ahorro con permisos', 'Savings from permits', 'Poupança com licenças'], ay: ['Calcula dos costes totales, el del reparto igual y el del reparto eficiente. Con CMg = a·x, el coste es ½·a·x².', 'Work out two total costs, equal split and efficient split. With MC = a·x, cost is ½·a·x².', 'Calcule dois custos totais, o da repartição igual e o da eficiente. Com CMg = a·x, o custo é ½·a·x².'], f(r) {
    let a, b, s; do { a = r.ent(1, 9); b = r.ent(1, 9); s = r.ent(1, 5) * 2; } while (a === b); const R = (a + b) * s, x = b * s, y = a * s, cu = (a + b) * (R / 2) ** 2 / 2, ce = (a * x * x + b * y * y) / 2, v = cu - ce;
    return {v, un: '€', q: () => T(`Dos empresas tienen costes marginales de reducción CMg_A = ${a}x y CMg_B = ${b}x (€/t). Hay que reducir ${R} t. ¿Cuánto se ahorra en total con permisos negociables frente a obligar a cada una a reducir ${num(R / 2)} t?`, `Two firms have marginal abatement costs MC_A = ${a}x and MC_B = ${b}x (€/t). ${R} t must be cut. How much is saved in total with tradable permits compared with forcing each to cut ${num(R / 2)} t?`, `Duas empresas têm custos marginais de redução CMg_A = ${a}x e CMg_B = ${b}x (€/t). É preciso reduzir ${R} t. Quanto se poupa no total com licenças negociáveis face a obrigar cada uma a reduzir ${num(R / 2)} t?`),
      pasos: () => `${T('igual', 'equal', 'igual')}: ½·(${a} + ${b})·${num(R / 2)}² = ${num(cu)}; ${T('permisos', 'permits', 'licenças')}: ½·${a}·${x}² + ½·${b}·${y}² = ${num(ce)} → ${num(v)}`,
      mal: [[2 * v, () => T('Falta el ½: el coste es el área bajo el coste marginal.', 'The ½ is missing: cost is the area under marginal cost.', 'Falta o ½: o custo é a área sob o custo marginal.')], [ce, () => T('Ese es el coste con permisos. Te piden la diferencia.', 'That is the cost with permits. You are asked for the difference.', 'Esse é o custo com licenças. Pede-se a diferença.')], [cu, () => T('Ese es el coste del reparto igual. Te piden la diferencia.', 'That is the cost of the equal split. You are asked for the difference.', 'Esse é o custo da repartição igual. Pede-se a diferença.')]]}; }},
  ri: {u: 3, n: ['Respuesta a un impuesto', 'Response to a tax', 'Resposta a um imposto'], ay: ['¿Hasta dónde le conviene reducir? Después suma lo que cuesta reducir y lo que paga por lo que sigue emitiendo.', 'How far is it worth cutting? Then add the abatement cost and the tax on what it still emits.', 'Até onde lhe convém reduzir? Depois some o que custa reduzir e o que paga pelo que continua a emitir.'], f(r) {
    const a = r.ent(1, 6), x = r.ent(3, 12) * 2, t = a * x, E = x + r.ent(5, 40), v = t * x / 2 + t * (E - x);
    return {v, un: '€', q: () => T(`Una empresa emite ${E} t y su coste marginal de reducción es ${a === 1 ? '' : a}x €/t. Se aprueba un impuesto de ${t} € por tonelada emitida. ¿Cuánto le cuesta en total, sumando reducción e impuesto, si minimiza su coste?`, `A firm emits ${E} t and its marginal abatement cost is ${a === 1 ? '' : a}x €/t. A tax of €${t} per tonne emitted is approved. What is its total cost, abatement plus tax, if it minimises cost?`, `Uma empresa emite ${E} t e o seu custo marginal de redução é ${a === 1 ? '' : a}x €/t. É aprovado um imposto de ${t} € por tonelada emitida. Quanto lhe custa no total, somando redução e imposto, se minimizar o seu custo?`),
      pasos: () => `${a}x = ${t} → x = ${x}; ½·${t}·${x} + ${t}·(${E} − ${x}) = ${num(v)}`,
      mal: [[t * E, () => T('Eso pagaría si no redujera nada: le conviene reducir mientras cueste menos que el impuesto.', 'That is what it would pay without cutting: it pays to cut while it costs less than the tax.', 'Isso pagaria se não reduzisse nada: convém-lhe reduzir enquanto custar menos do que o imposto.')], [t * (E - x), () => T('Falta sumar lo que le cuesta reducir.', 'Add what abatement costs it.', 'Falta somar o que lhe custa reduzir.')], [t * x / 2, () => T('Falta el impuesto por las emisiones que mantiene.', 'Add the tax on the emissions it keeps.', 'Falta o imposto pelas emissões que mantém.')]]}; }}
};
const TIPOS = Object.keys(GEN);
/* repite el sorteo hasta que ningún error típico quede cerca de la solución: si no, se daría por buena una respuesta mal razonada */
function problema(id, sem) { for (let k = 0; ; k++) { const g = GEN[id].f(azar(id + '|' + sem + (k || ''))), lejos = g.mal.every(m => isFinite(m[0]) && (g.abs ? Math.abs(m[0] - g.v) > 2 * g.abs : !cerca(m[0], g.v, .04))); if (lejos || k > 60) { if (typeof g.un === 'function') g.un = g.un(); return g; } } }
const aciertaP = (g, s) => { const x = leeNum(s, g.v); return !isNaN(x) && (g.abs ? Math.abs(x - g.v) <= g.abs : cerca(x, g.v, g.tol || .01)); };
const errorTipico = (g, s) => g.mal.findIndex(m => cerca(leeNum(s, m[0]), m[0], .012));
/* versión tipo test: la correcta es la 0; los distractores son los errores típicos */
function testDe(id, sem) { const g = problema(id, sem), o = [g.v]; [...g.mal.map(m => m[0]), g.v * 1.5, g.v * .5, g.v * 2, g.v * .75].forEach(x => { if (o.length < 4 && isFinite(x) && o.every(y => num(y) !== num(x))) o.push(x); }); return {g, o}; }

/* ══ LABORATORIO: cinco simuladores, cada uno con una predicción y un reto que corrige el código ══ */
const LABS = {
  mer: {u: 1, par(r) { const tipo = r.ent(0, 3), b = r.ent(2, 4), d = r.ent(1, 3), P0 = r.ent(10, 18), Q0 = d * P0 + r.ent(20, 40), k = r.ent(3, 6) * (b + d), s = [1, -1, 1, -1][tipo], dem = tipo < 2; const a = Q0 + b * P0, c = Q0 - d * P0, a1 = dem ? a + s * k : a, c1 = dem ? c : c + s * k; return {tipo, a, b, c, d, a1, c1, P0, Q0, P1: (a1 - c1) / (b + d), Q1: (a1 * d + c1 * b) / (b + d)}; },
    ctl: p => ({min: 0, max: 36, step: .5, ini: p.P0}), opt: p => p.P1, tol: .25, pred: p => p.tipo },   // 0 demanda ↑ · 1 demanda ↓ · 2 oferta ↑ · 3 oferta ↓
  pig: {u: 2, par(r) { const b = r.ent(1, 2), d = r.ent(1, 2), k = r.ent(5, 10), Qs = k + r.ent(8, 18), c = r.ent(6, 14), e = (b + d) * k; return {b, d, e, c, Qs, Qm: Qs + k, A: c + (b + d) * (Qs + k)}; },
    ctl: p => ({min: 0, max: 60, step: 1, ini: 0}), opt: p => p.e, tol: .5, pred: () => 0 },
  per: {u: 3, par(r) { let a, b; do { a = r.ent(1, 6); b = r.ent(1, 6); } while (Math.max(a, b) / Math.min(a, b) < 1.4); const s = r.ent(3, 7); return {a, b, R: (a + b) * s, x: b * s}; },
    ctl: p => ({min: 0, max: p.R, step: 1, ini: Math.round(p.R / 2)}), opt: p => p.x, tol: .5, pred: p => p.a < p.b ? 0 : 1 },
  via: {u: 2, par(r) { const be = r.de([.5, 1, 2]), C = r.ent(3, 12), f = r.ent(5, 12); return {be, C, f, al: be * (C + 2 * f)}; },
    ctl: () => ({min: 0, max: 30, step: .5, ini: 0}), opt: p => p.f, tol: .25, pred: () => 0 },
  van: {u: 3, par(r) { let p, t; do { p = {I: r.ent(10, 20) * 10, n: r.ent(8, 20), B: r.ent(3, 8) * 5}; t = tir(p); } while (!(t > 2.5 && t < 14)); return {...p, t}; },
    ctl: () => ({min: 0, max: 18, step: .1, ini: 0}), opt: p => p.t, tol: .15, pred: () => 1 }
};
const vanDe = (p, i) => -p.I + (i ? p.B * (1 - (1 + i / 100) ** -p.n) / (i / 100) : p.B * p.n);
function tir(p) { if (vanDe(p, 0) <= 0) return 0; let a = 0, b = 100; for (let k = 0; k < 60; k++) { const m = (a + b) / 2; vanDe(p, m) > 0 ? a = m : b = m; } return a; }
const parLab = (id, sem) => LABS[id].par(azar('lab|' + id + '|' + sem));
const aciertaLab = (id, sem, r) => { const l = LABS[id], p = parLab(id, sem); return r && r.pred === l.pred(p) && Math.abs(r.x - l.opt(p)) <= l.tol + 1e-9; };

/* ══ SIMULACRO con la estructura de la guía: 20 test de teoría, 10 test de prácticas y 4 problemas ══ */
function examen(sem) {
  const teo = UNIDADES.flatMap((u, k) => { const b = BANCO.filter(x => x.u === u.u); return baraja(b.length, sem + '|t' + u.u).slice(0, [7, 7, 6][k]).map(i => ({k: 't', id: b[i].id})); });
  const pr = UNIDADES.map(u => { const l = TIPOS.filter(i => GEN[i].u === u.u); return l[azar(sem + '|p' + u.u).ent(0, l.length - 1)]; }), resto = TIPOS.filter(i => !pr.includes(i)), o = baraja(resto.length, sem + '|r');
  return [...baraja(teo.length, sem + '|o').map(i => teo[i]), ...o.map(i => ({k: 'm', id: resto[i], sem: sem + 'm'})), ...[...pr, resto[o[0]]].map((id, i) => ({k: 'g', id, sem: sem + 'g' + i}))];
}
const aciertaEx = (q, r) => q.k === 'g' ? aciertaP(problema(q.id, q.sem), r) : r === 0;
const blanco = r => r === undefined || r === null || r === '';
function notaExamen(sem, r) {
  const E = GUIA.examen, p = {t: 0, m: 0, g: 0}, n = {ok: 0, mal: 0, bl: 0};
  examen(sem).forEach((q, i) => { const b = blanco(r[i]), ok = !b && aciertaEx(q, r[i]); n[b ? 'bl' : ok ? 'ok' : 'mal']++; if (!b) p[q.k] += q.k === 'g' ? (ok ? E.problemas / E.nPr : 0) : ok ? E.acierto : -E.fallo; });
  return {...p, total: Math.max(0, p.t + p.m + p.g), ...n};
}
/* calificación de la asignatura según la guía: máximo entre continua y única; la continua exige 2 de 5 en el examen. prac: [[nota 0-10, tarde]] */
function notaGuia(ex, prac, grupo) {
  const P = prac.reduce((s, [n, tarde], i) => s + GUIA.practicas[i][1] * n / 10 * (tarde ? 1 - GUIA.tarde : 1), 0), G = GUIA.grupo * grupo / 10, cont = ex + P + G, unica = ex * 2, pasa = ex >= GUIA.examen.minimo;
  return {P, G, cont, unica, pasa, final: pasa ? Math.max(cont, unica) : unica};
}

/* ══ dominio, repaso espaciado y elección de la siguiente actividad: mismos eventos → misma ruta ══ */
const DIA = 864e5;
function dominio(ev, ahora) {
  const o = {}; for (const e of ev) { if (!e.u) continue; const u = o[e.u] || (o[e.u] = {p: .3, n: 0, t: 0}); u.p += (u.n > 2 ? .2 : .3) * ((e.ok ? 1 : 0) - u.p); u.n++; u.t = e.t; }
  for (const k in o) { const u = o[k]; u.act = .3 + (u.p - .3) * Math.exp(-Math.max(0, ahora - u.t) / DIA / (4 + 3 * u.n)); } return o;
}
const INTERV = [0, 1, 3, 7, 16, 35];
function repasa(st, ok, ahora) { const b = ok ? Math.min(5, ((st && st.b) || 0) + 1) : 0; return {b, prox: ahora + (ok ? INTERV[b] * DIA : 6e5), n: ((st && st.n) || 0) + 1}; }
function elige(pool, est, ev, ahora) {
  const dom = dominio(ev, ahora), ult = ev.filter(e => pool.some(x => x.id === e.id)).slice(-1)[0], rec = new Set(ev.slice(-5).map(e => e.id));
  const venc = pool.filter(x => est[x.id] && est[x.id].prox <= ahora && !rec.has(x.id)).sort((a, b) => est[a.id].prox - est[b.id].prox);
  if (venc.length) return {x: venc.find(v => !ult || v.u !== ult.u) || venc[0], por: 'repaso'};
  let us = [...new Set(pool.map(x => x.u))].map(u => ({u, d: dom[u] ? dom[u].act : 0, n: dom[u] ? dom[u].n : 0})).sort((a, b) => a.d - b.d || a.n - b.n || a.u - b.u);
  if (ult && us.length > 1 && us[0].u === ult.u) us = [us[1], us[0], ...us.slice(2)];
  for (const c of us) { const l = pool.filter(x => x.u === c.u && !rec.has(x.id)).sort((a, b) => ((est[a.id] || {n: 0}).n - (est[b.id] || {n: 0}).n) || hashSem(a.id + ev.length) - hashSem(b.id + ev.length)); if (l.length) return {x: l[0], por: !c.n ? 'nueva' : 'flojo'}; }
  return {x: pool[0], por: 'flojo'};
}

/* ══ programa electoral: encaje orientativo entre fallo e instrumento (2 habitual, 1 posible, 0 débil) ══ */
const FALLOS = {ext: ['Externalidad negativa (contaminación)', 'Negative externality (pollution)', 'Externalidade negativa (poluição)'], pub: ['Bien público (clima, biodiversidad)', 'Public good (climate, biodiversity)', 'Bem público (clima, biodiversidade)'], com: ['Recurso común sobreexplotado (acuífero, pesca)', 'Overused common resource (aquifer, fishery)', 'Recurso comum sobre-explorado (aquífero, pesca)'], inf: ['Información asimétrica (etiquetas, consumo)', 'Asymmetric information (labels, consumption)', 'Informação assimétrica (rótulos, consumo)']};
const INSTR = {imp: ['Impuesto o tasa ambiental', 'Environmental tax or charge', 'Imposto ou taxa ambiental'], per: ['Permisos o cuotas negociables', 'Tradable permits or quotas', 'Licenças ou quotas negociáveis'], nor: ['Norma o prohibición', 'Standard or ban', 'Norma ou proibição'], sub: ['Subvención o incentivo', 'Subsidy or incentive', 'Subsídio ou incentivo'], der: ['Derechos de uso o concesión', 'Use rights or concession', 'Direitos de uso ou concessão'], inv: ['Inversión o provisión pública', 'Public investment or provision', 'Investimento ou provisão pública'], eti: ['Información o etiquetado', 'Information or labelling', 'Informação ou rotulagem']};
const ENCAJE = {ext: {imp: 2, per: 2, nor: 2, sub: 1, der: 1, inv: 1, eti: 0}, pub: {imp: 1, per: 1, nor: 1, sub: 2, der: 0, inv: 2, eti: 0}, com: {imp: 2, per: 2, nor: 2, sub: 0, der: 2, inv: 1, eti: 0}, inf: {imp: 0, per: 0, nor: 2, sub: 0, der: 0, inv: 1, eti: 2}};

/* ══ registro de actividad encadenado: permite ver si alguien editó una copia. Es una señal, no una prueba ══ */
const huella = (prev, e) => sha256js(new TextEncoder().encode(prev + canon({...e, h: undefined}))).slice(0, 16);
function anade(ev, e) { const x = {...e}; x.h = huella(ev.length ? ev[ev.length - 1].h : APP, x); ev.push(x); return x; }
const cadenaOk = ev => { let p = APP; for (const e of ev) { if (huella(p, e) !== e.h) return false; p = e.h; } return true; };

/* ══ EVALUACIÓN DE UNA ENTREGA ══ */
const itemDe = id => BANCO.find(x => x.id === id);
const temaDe = t => TEMAS.find(x => x.id === t), nTema = t => +t.slice(1);
/* acierto por tema: proporción de preguntas acertadas en su último intento entre las practicadas */
const porTema = ev => { const ult = {}; ev.filter(e => e.k === 't').forEach(e => { ult[e.id] = e.ok; }); return TEMAS.map(t => { const ids = Object.keys(ult).filter(id => id.startsWith(t.id + '_')); return {t, n: ids.length, p: ids.length ? ids.filter(id => ult[id]).length / ids.length : 0, total: BANCO.filter(x => x.tema === t.id).length}; }); };
/* vuelve a corregir una respuesta desde cero; null si no se reconoce */
function recorrige(e) {
  try {
    if (e.k === 't') return itemDe(e.id) ? e.r === 0 : null;
    if (e.k === 'g') return GEN[e.id] ? aciertaP(problema(e.id, e.sem), e.r) : null;
    if (e.k === 'l') return LABS[e.id] ? aciertaLab(e.id, e.sem, e.r) : null;
    if (e.k === 'x') return notaExamen(e.sem, e.r || {}).total;
  } catch {} return null;
}
const CRIT0 = {w: {t: 25, g: 35, l: 15, x: 25, e: 0}, objT: 40, objG: 2};
/* Nota propuesta, transparente y reproducible (0-10 en cada parte):
   test: preguntas cuya última respuesta es correcta / objetivo por unidad · problemas: aciertos en las últimas «objG» variantes distintas de cada tipo
   laboratorio: retos superados / 5 · simulacro: el mejor, sobre 5 · programa: solo si el docente lo puntúa */
function evalua(ent, crit = CRIT0, rub = null) {
  const ev = ent.eventos || [], vistas = new Set(), val = []; let dif = 0, rep = 0, desc = 0, ia = 0;
  for (const e of ev) {
    if (e.k === 'i') { ia++; continue; }
    const ok = recorrige(e); if (ok === null) { desc++; continue; }
    if (e.k === 'x' ? Math.abs((e.ok ?? 0) - ok) > 1e-6 : !!e.ok !== ok) dif++;
    if (e.k !== 't') { const c = e.k + e.id + e.sem; if (vistas.has(c)) { rep++; continue; } vistas.add(c); }
    val.push({...e, ok});
  }
  const ult = {}; val.filter(e => e.k === 't').forEach(e => { ult[e.id] = e.ok; });
  const tU = UNIDADES.map(u => { const l = BANCO.filter(x => x.u === u.u && ult[x.id]).length; return Math.min(1, l / crit.objT); });
  const gT = Object.fromEntries(TIPOS.map(id => { const l = val.filter(e => e.k === 'g' && e.id === id); return [id, {n: l.length, p: l.slice(-crit.objG).filter(e => e.ok).length / crit.objG}]; }));
  const lab = Object.fromEntries(Object.keys(LABS).map(id => [id, val.some(e => e.k === 'l' && e.id === id && e.ok)])), xs = val.filter(e => e.k === 'x'), med = a => a.reduce((s, x) => s + x, 0) / a.length;
  const p = {t: med(tU) * 10, g: med(Object.values(gT).map(x => x.p)) * 10, l: Object.values(lab).filter(Boolean).length / 5 * 10, x: xs.length ? Math.max(...xs.map(e => e.ok)) * 2 : 0, e: rub && rub.every(x => x !== null) ? rub.reduce((s, x) => s + x, 0) : null};
  const ks = Object.keys(p).filter(k => crit.w[k] > 0), W = ks.reduce((s, k) => s + crit.w[k], 0), falta = ks.some(k => p[k] === null), nota = W && !falta ? Math.round(ks.reduce((s, k) => s + crit.w[k] * p[k], 0) / W * 10) / 10 : null;
  const dias = new Set(val.map(e => new Date(e.t).toDateString())).size, mst = val.filter(e => e.k === 't' && e.ms).map(e => e.ms).sort((a, b) => a - b), med_ms = mst.length >= 10 ? mst[Math.floor(mst.length / 2)] : null;
  const av = []; if (dif) av.push(['dif', dif]); if (!cadenaOk(ev)) av.push(['cad']); if (rep) av.push(['rep', rep]); if (desc) av.push(['desc', desc]); if (med_ms !== null && med_ms < 4000) av.push(['rap', Math.round(med_ms / 100) / 10]); if (val.length >= 30 && dias === 1) av.push(['dia']); if (val.some((e, i) => i && e.t < val[i - 1].t - 6e4)) av.push(['rel']); if (ent.banco && ent.banco !== VBANCO()) av.push(['ver']);
  return {p, nota, falta, tU, gT, lab, xs, val, dias, av, ult, ia};
}
/* versión del contenido: si cambian preguntas o problemas, el panel avisa de que la entrega se hizo con otros */
let _vb; const VBANCO = () => _vb || (_vb = hashSem(BANCO.map(x => x.id + x.q[0] + x.o[0][0]).join('|') + TIPOS.map(i => i + GEN[i].f).join('|')).toString(36));

/* filtro del tutor: elimina frases con una cifra que coincide con un resultado y no está en el enunciado */
function sinFugas(texto, secretos, enunciado) {
  const ns = s => (String(s).match(/\d[\d.,]*\d|\d/g) || []).flatMap(x => [parseFloat(x.replace(/\.(?=\d{3}(\D|$))/g, '').replace(',', '.')), parseFloat(x.replace(/,(?=\d{3}(\D|$))/g, ''))]), vis = ns(enunciado); let q = 0;
  const l = String(texto).split(/(?<=[.!?;])\s+|\n/).filter(s => { const mal = ns(s).some(x => x && !vis.includes(x) && secretos.some(y => y && Math.abs(x - Math.abs(y)) <= Math.abs(y) * .015)); if (mal) q++; return !mal; });
  return {texto: l.join(' ').trim(), quitadas: q};
}
