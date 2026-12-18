/* ══ Currículo como datos. Otra asignatura u otra universidad adapta la app cambiando este fichero. ══
   Textos de la guía: literales en español (Guía Docente 1578, curso 2026-2027); en inglés y portugués, traducción propia.
   Los apuntes de los temas están en temas.js y el banco de 500 preguntas, en banco.js (generado por banco/build.py),
   ambos en español, el idioma de la asignatura, y en borrador: pendientes de revisión por el profesorado. */
const GUIA = {codigo: '1578', nombre: 'ECONOMÍA Y POLÍTICA AMBIENTAL', curso: '2026-2027', ects: '4,5',
  /* puntos de la guía (pp. 6-7) */
  examen: {teoria: 2, practicas: 1, problemas: 2, acierto: .1, fallo: .025, nT: 20, nP: 10, nPr: 4, minimo: 2},
  practicas: [['1.1', .2], ['1.2', .4], ['1.3', .2], ['2.1', .8], ['2.2', .3], ['3.1', .6], ['3.2', .3], ['3.3', .2]], tarde: .3, grupo: 2};
const UNIDADES = [
  {u: 1, c: '#1F6FB2', t: ['Fundamentos de Economía', 'Foundations of Economics', 'Fundamentos de Economia'],
    o: ['Adquirir los conocimientos básicos sobre economía, especialmente en lo concerniente al mercado.', 'Acquire basic knowledge of economics, especially regarding the market.', 'Adquirir os conhecimentos básicos sobre economia, especialmente no que diz respeito ao mercado.'],
    m: ['Calcular equilibrios, elasticidades, excedentes y beneficios, y predecir cómo cambian.', 'Calculate equilibria, elasticities, surpluses and profits, and predict how they change.', 'Calcular equilíbrios, elasticidades, excedentes e lucros, e prever como mudam.']},
  {u: 2, c: '#0E7C6B', t: ['Economía ambiental', 'Environmental economics', 'Economia ambiental'],
    o: ['Adquirir los conocimientos básicos sobre la economía ambiental y sus aplicaciones prácticas.', 'Acquire basic knowledge of environmental economics and its practical applications.', 'Adquirir os conhecimentos básicos sobre a economia ambiental e as suas aplicações práticas.'],
    m: ['Identificar fallos de mercado, medir su coste y valorar bienes ambientales sin precio.', 'Identify market failures, measure their cost and value environmental goods that have no price.', 'Identificar falhas de mercado, medir o seu custo e valorar bens ambientais sem preço.']},
  {u: 3, c: '#9A6400', t: ['Política ambiental', 'Environmental policy', 'Política ambiental'],
    o: ['Adquirir los conocimientos básicos sobre la política económica aplicada al medioambiente en cuanto a sus principios, instrumentos y evaluación.', 'Acquire basic knowledge of economic policy applied to the environment: its principles, instruments and evaluation.', 'Adquirir os conhecimentos básicos sobre a política económica aplicada ao ambiente quanto aos seus princípios, instrumentos e avaliação.'],
    m: ['Elegir y calibrar instrumentos, y comparar su coste, eficacia y reparto.', 'Choose and calibrate instruments, and compare their cost, effectiveness and distribution.', 'Escolher e calibrar instrumentos, e comparar o seu custo, eficácia e distribuição.']}
];
