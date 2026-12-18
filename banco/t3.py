from base import C, N
# Tema 3 · El mercado (II): beneficio y competencia (55)

N('Una empresa competitiva tiene CT = 100 + 4q + q². ¿Qué cantidad produce si el precio es 30?',
  '13', '15', '10', '26',
  'P = CMg: 30 = 4 + 2q, de donde q = 13.', (30 - 4) / 2)
N('Con CT = 100 + 4q + q² y precio 30, ¿cuál es el beneficio máximo?',
  '69', '169', '−31', '390',
  'q = 13. Ingresos 390; costes 100 + 52 + 169 = 321. Beneficio 69.', 30 * 13 - (100 + 4 * 13 + 169))
N('Con CT = 100 + 4q + q², ¿cuál es el mínimo del coste medio?',
  '24', '20', '14', '10',
  'CMe = 100/q + 4 + q, mínimo donde CMg = CMe: 4 + 2q = 100/q + 4 + q, q = 10; CMe = 10 + 4 + 10 = 24.', 24)
C('Con CT = 100 + 4q + q² y un precio de 20, la empresa pierde dinero. ¿Qué debe hacer a corto plazo?',
  'Producir 8 unidades: pierde 36, menos que los 100 de coste fijo que perdería cerrando',
  'Cerrar, porque el precio está por debajo del coste medio mínimo (24)',
  'Producir 10 unidades, donde el coste medio es mínimo',
  'Subir el precio hasta cubrir el coste medio',
  'Mientras el precio supere el mínimo del coste variable medio (4), producir reduce las pérdidas frente a cerrar.')
C('¿A partir de qué precio cierra a corto plazo una empresa competitiva?',
  'Cuando el precio cae por debajo del mínimo del coste variable medio',
  'Cuando el precio cae por debajo del mínimo del coste medio',
  'Cuando el beneficio es cero',
  'Cuando el coste fijo supera a los ingresos',
  'El coste fijo se paga igual: lo relevante es cubrir los costes variables.')
C('En un mercado competitivo las empresas obtienen beneficios económicos positivos. ¿Qué ocurrirá a largo plazo?',
  'Entrarán empresas, aumentará la oferta y bajará el precio hasta el mínimo del coste medio',
  'Las empresas actuales subirán el precio',
  'Saldrán empresas porque aumentan los costes',
  'El mercado se convertirá en un monopolio',
  'Con libre entrada, los beneficios extraordinarios atraen competidores hasta que el beneficio económico es cero.')
C('A largo plazo en competencia perfecta, el beneficio económico es cero. ¿Qué significa para las empresas?',
  'Que ganan lo mismo que en su mejor alternativa: cubren todos sus costes, incluido el del capital propio',
  'Que no obtienen ningún ingreso',
  'Que están a punto de cerrar',
  'Que su beneficio contable también es cero',
  'Beneficio económico cero no es ruina: el beneficio contable puede ser positivo.')
C('El coste marginal de una empresa está por encima de su coste medio. ¿Qué ocurre con el coste medio si produce una unidad más?',
  'Aumenta', 'Disminuye', 'No cambia', 'Se iguala al coste fijo medio',
  'Si la unidad adicional cuesta más que la media, la media sube.')
C('¿Qué representa la curva de oferta a corto plazo de una empresa competitiva?',
  'Su coste marginal por encima del mínimo del coste variable medio',
  'Su coste medio total',
  'Su coste marginal en todo su recorrido',
  'Su coste variable medio',
  'Para cada precio, la empresa produce donde P = CMg, siempre que el precio cubra el coste variable medio.')
N('Un monopolio afronta la demanda P = 100 − 2q y tiene coste marginal constante de 20. ¿Qué cantidad produce?',
  '20', '40', '25', '30',
  'IMg = 100 − 4q = 20 → q = 20. En competencia se producirían 40.', (100 - 20) / 4)
N('Monopolio con demanda P = 100 − 2q y CMg = 20. ¿Qué precio fija?',
  '60', '20', '40', '80',
  'Con q = 20: P = 100 − 40 = 60.', 100 - 2 * 20)
N('Monopolio con demanda P = 100 − 2q y CMg = 20 (sin costes fijos). ¿Cuál es la pérdida de eficiencia frente a la competencia?',
  '400', '800', '1600', '200',
  'Competencia: q = 40, P = 20. Monopolio: q = 20, P = 60. Triángulo: ½ · 20 · 40 = 400.', 0.5 * (40 - 20) * (60 - 20))
N('Monopolio con demanda P = 100 − 2q y CMg = 20, sin costes fijos. ¿Cuál es su beneficio?',
  '800', '1200', '400', '1600',
  '(60 − 20) · 20 = 800.', (60 - 20) * 20)
C('¿Por qué un monopolio nunca produce en el tramo inelástico de su demanda?',
  'Porque ahí el ingreso marginal es negativo: producir menos aumentaría ingresos y reduciría costes',
  'Porque la ley se lo impide',
  'Porque ahí el coste marginal es negativo',
  'Porque en ese tramo la demanda es nula',
  'Con |E| < 1, bajar la cantidad sube el precio más que proporcionalmente: el ingreso aumenta.')
C('Una actividad contaminante pasa de estar en manos de muchas empresas competitivas a un monopolio. Desde el punto de vista del bienestar social, ¿qué puede ocurrir?',
  'Que el monopolio, al producir menos, quede más cerca del óptimo social, aunque no es seguro',
  'Que el bienestar empeore siempre, porque el monopolio es ineficiente',
  'Que el bienestar mejore siempre, porque se reduce la contaminación',
  'Que la cantidad producida aumente',
  'Hay dos distorsiones que van en sentido contrario: el poder de mercado reduce la producción y la externalidad la aumenta.')
C('¿Qué característica define un monopolio natural?',
  'Una sola empresa puede abastecer el mercado a menor coste que varias, por economías de escala',
  'La empresa controla un recurso natural',
  'El Estado le concede el monopolio por ley',
  'Produce bienes naturales, como agua o madera',
  'La red de distribución de agua o electricidad es el ejemplo clásico: duplicarla sería ineficiente.')
C('¿Cómo se suele regular un monopolio natural como la red de distribución de agua?',
  'Con regulación del precio (por coste medio o con incentivos) o mediante gestión pública',
  'Dividiéndolo en varias empresas competidoras',
  'Prohibiéndolo',
  'Dejando que fije el precio libremente',
  'Dividirlo elevaría los costes; se regula el precio o se gestiona públicamente.')
C('Si en un monopolio natural se fija el precio igual al coste marginal, ¿qué problema aparece?',
  'La empresa tiene pérdidas, porque el coste medio es decreciente y está por encima del marginal',
  'La empresa obtiene beneficios extraordinarios',
  'Aparece un exceso de demanda',
  'La empresa produce menos que el monopolista',
  'Con coste medio decreciente, CMg < CMe: el precio no cubre los costes fijos y hace falta subvención o tarifa en dos partes.')
C('¿Qué diferencia el beneficio contable del económico?',
  'El económico resta además los costes de oportunidad de los recursos propios',
  'El contable incluye los impuestos y el económico no',
  'El económico solo se calcula a largo plazo',
  'Son iguales en las empresas públicas',
  'El contable resta costes explícitos; el económico, todos los costes de oportunidad.')
C('En un mercado competitivo a largo plazo, sube el precio de los derechos de emisión que usan todas las empresas. ¿Qué ocurre?',
  'Sube el coste medio mínimo, sube el precio y algunas empresas salen hasta que el beneficio vuelve a cero',
  'Las empresas absorben el coste sin cambiar el precio',
  'Entran nuevas empresas',
  'El beneficio económico pasa a ser positivo a largo plazo',
  'A largo plazo el precio iguala el coste medio mínimo; si este sube, el precio sube y la cantidad del mercado baja.')
C('¿Qué es la eficiencia asignativa?',
  'Producir hasta donde el precio, que mide el valor marginal para los consumidores, iguala al coste marginal',
  'Producir al mínimo coste medio',
  'Producir la máxima cantidad posible con los recursos',
  'Repartir la producción de forma equitativa',
  'Si P > CMg, la sociedad valora la última unidad más de lo que cuesta: hay que producir más.')
C('¿Por qué el monopolio no alcanza la eficiencia asignativa?',
  'Porque fija un precio superior al coste marginal',
  'Porque produce con costes medios altos',
  'Porque no maximiza beneficios',
  'Porque produce más que la competencia',
  'El monopolista iguala IMg y CMg; como IMg < P, el precio queda por encima del CMg.')
C('Un cártel de fabricantes acuerda restringir la producción. ¿Por qué estos acuerdos tienden a ser inestables?',
  'Porque cada miembro gana más produciendo más que su cuota si los demás la respetan',
  'Porque la demanda es perfectamente elástica',
  'Porque los costes fijos son muy altos',
  'Porque el precio del cártel es demasiado bajo',
  'Es un dilema del prisionero: el incentivo individual a romper el acuerdo es fuerte.')
C('¿Qué característica tiene la competencia monopolística?',
  'Muchas empresas con productos diferenciados y libre entrada',
  'Pocas empresas con producto homogéneo',
  'Una empresa con un producto sin sustitutivos',
  'Muchas empresas con producto idéntico y precio fijado',
  'Ejemplo: restaurantes o productos con distintas etiquetas ecológicas; tienen cierto poder sobre el precio.')
C('Una empresa vende un producto con ecoetiqueta y su demanda es menos elástica que la de sus competidoras. ¿Qué le permite?',
  'Fijar un precio algo superior sin perder a todos sus clientes',
  'Vender cualquier cantidad al precio de mercado',
  'Producir donde el precio iguala al coste medio',
  'Evitar la competencia de nuevas empresas a largo plazo',
  'La diferenciación da cierto poder de mercado; con libre entrada, a largo plazo el beneficio tiende a cero.')
N('Una empresa competitiva vende a 12 €. Su coste variable medio mínimo es 8 € y su coste medio mínimo, 15 €. Produce 1000 unidades donde CMe = 16 € y CVMe = 9 €. ¿Cuál es su beneficio?',
  '−4000 €', '3000 €', '−7000 €', '−3000 €',
  '(12 − 16) · 1000 = −4000 €. Aun así produce: cubre los costes variables y parte de los fijos (cerrando perdería 7000).', (12 - 16) * 1000)
N('En el caso anterior (P = 12, CMe = 16, CVMe = 9, q = 1000), ¿cuánto perdería la empresa si cerrara a corto plazo?',
  '7000 €', '4000 €', '0 €', '16.000 €',
  'Perdería el coste fijo: (CMe − CVMe) · q = (16 − 9) · 1000 = 7000 €.', (16 - 9) * 1000)
C('¿Qué ocurre a largo plazo con una empresa que obtiene pérdidas en un mercado competitivo?',
  'Sale del mercado si no puede cubrir todos sus costes',
  'Sigue produciendo indefinidamente si cubre los costes variables',
  'Se convierte en monopolio',
  'Obtiene subvenciones automáticamente',
  'A largo plazo no hay costes fijos: si el precio no cubre el coste medio, la empresa abandona.')
N('Una empresa tiene CT = 50 + 2q². ¿Cuál es su coste marginal cuando q = 5?',
  '20', '10', '15', '100',
  'CMg = dCT/dq = 4q = 20.', 4 * 5)
N('Con CT = 50 + 2q², ¿a qué cantidad es mínimo el coste medio?',
  '5', '10', '25', '2,5',
  'CMe = 50/q + 2q. Igualando con CMg = 4q: 50/q + 2q = 4q → q² = 25, q = 5.', 5)
C('¿Qué indica una curva de coste medio a largo plazo decreciente en todo el rango relevante?',
  'Economías de escala: las empresas grandes producen más barato',
  'Deseconomías de escala',
  'Rendimientos constantes a escala',
  'Que el coste marginal es creciente',
  'Las economías de escala favorecen pocas empresas grandes o incluso un monopolio natural.')
C('Una ciudad tiene una única planta de tratamiento de residuos, con grandes costes fijos. ¿Qué estructura de mercado es probable?',
  'Monopolio natural', 'Competencia perfecta', 'Competencia monopolística', 'Oligopolio colusivo',
  'Los costes fijos elevados y la red hacen que una sola planta sea lo más barato.')
C('¿Qué es el excedente del productor de una empresa competitiva a corto plazo?',
  'Los ingresos menos los costes variables',
  'Los ingresos menos los costes totales',
  'El beneficio contable',
  'El coste fijo',
  'El excedente del productor es el área entre el precio y la oferta (CMg); difiere del beneficio en el coste fijo.')
C('¿Por qué una empresa competitiva no baja su precio para vender más?',
  'Porque puede vender toda su producción al precio de mercado: bajarlo solo le haría perder ingresos',
  'Porque la ley lo prohíbe',
  'Porque bajar el precio reduce la demanda',
  'Porque sus costes medios son crecientes',
  'Ante una demanda perfectamente elástica para ella, no tiene sentido cobrar menos que el mercado.')
C('En un mercado con muchas empresas, una de ellas adopta una tecnología más limpia y barata que el resto no conoce. ¿Qué ocurre a corto plazo?',
  'Obtiene beneficios extraordinarios, porque vende al mismo precio con costes menores',
  'Baja el precio de mercado y todas pierden',
  'Su beneficio es cero, como el de las demás',
  'Debe subir su precio para cubrir la inversión',
  'Una empresa no mueve el precio; si sus costes bajan, gana más. Con difusión de la tecnología, el beneficio desaparecerá.')
C('¿Qué ocurre con el precio en un mercado competitivo a largo plazo si la tecnología limpia y barata se difunde a todas las empresas?',
  'Baja hasta el nuevo mínimo del coste medio',
  'Sube, porque aumenta la demanda',
  'No cambia',
  'Baja por debajo del coste medio',
  'La entrada y la imitación trasladan la mejora a los consumidores mediante precios más bajos.')
C('Un monopolista sufre un aumento de su coste marginal por una norma ambiental. ¿Qué ocurre?',
  'Reduce la cantidad y sube el precio, aunque menos que el aumento de coste en el caso lineal',
  'Sube el precio exactamente en el aumento de coste',
  'No cambia nada, porque fija el precio que quiere',
  'Aumenta la cantidad para compensar',
  'Con demanda lineal y CMg constante, el precio sube la mitad del aumento del coste marginal.')
N('Monopolio con demanda P = 100 − 2q. El coste marginal sube de 20 a 30 por una norma ambiental. ¿Cuánto sube el precio?',
  '5', '10', '2,5', '0',
  'Antes q = 20 y P = 60. Ahora 100 − 4q = 30 → q = 17,5 y P = 65.', 65 - 60)
C('¿Qué afirmación sobre el oligopolio es correcta?',
  'Las decisiones de cada empresa dependen de lo que espera que hagan las otras',
  'Cada empresa es precio-aceptante',
  'No existen barreras de entrada',
  'El producto es siempre homogéneo',
  'La interdependencia estratégica es lo que distingue al oligopolio.')
C('Una empresa obtiene ingresos de 500.000 €, costes explícitos de 420.000 € y sus socios podrían ganar 100.000 € invirtiendo el capital en otro sitio. ¿Debería seguir en la actividad?',
  'No: su beneficio económico es negativo (−20.000 €)',
  'Sí: su beneficio contable es positivo (80.000 €)',
  'Sí: cubre los costes explícitos',
  'Es indiferente',
  'Beneficio económico = 500.000 − 420.000 − 100.000. A largo plazo, el capital iría a su mejor uso.')
C('¿Qué ocurre con el beneficio de una empresa competitiva si produce más allá del punto en que P = CMg?',
  'Disminuye, porque cada unidad adicional cuesta más de lo que ingresa',
  'Aumenta, porque vende más',
  'No cambia',
  'Aumenta mientras el precio supere el coste medio',
  'Pasado P = CMg, el margen de cada unidad adicional es negativo.')
C('¿Qué afirmación sobre los costes fijos es correcta a corto plazo?',
  'No influyen en la cantidad que maximiza el beneficio',
  'Determinan la cantidad óptima',
  'Se reducen al producir más',
  'Desplazan la curva de coste marginal',
  'El coste marginal no depende del coste fijo; este solo influye en si hay beneficio o pérdida.')
C('¿Qué ocurre con el coste fijo medio cuando aumenta la producción?',
  'Disminuye siempre', 'Aumenta siempre', 'Primero baja y luego sube', 'No cambia',
  'El coste fijo se reparte entre más unidades: CF/q decrece.')
N('Demanda de mercado P = 120 − Q. En competencia perfecta con CMg = CMe = 40, ¿qué cantidad se produce?',
  '80', '40', '120', '60',
  'P = CMg: 120 − Q = 40 → Q = 80.', 120 - 40)
N('Con la demanda P = 120 − Q y CMg = 40, ¿cuánto produciría un monopolio?',
  '40', '80', '60', '20',
  'IMg = 120 − 2Q = 40 → Q = 40, la mitad que en competencia con demanda lineal y coste constante.', 40)
N('Con P = 120 − Q y CMg = 40, ¿cuánto excedente del consumidor se pierde al pasar de competencia a monopolio?',
  '2400', '1600', '3200', '800',
  'Competencia: EC = ½ · 80 · 80 = 3200. Monopolio: P = 80, EC = ½ · 40 · 40 = 800. Pérdida 2400 (1600 van al monopolista como beneficio y 800 es pérdida de eficiencia).', 3200 - 800)
C('En el caso anterior, la pérdida de excedente del consumidor (2400) es mayor que la pérdida de eficiencia (800). ¿Por qué?',
  'Porque 1600 son una transferencia al monopolista, no una pérdida para la sociedad',
  'Porque la pérdida de eficiencia no incluye a los consumidores',
  'Porque el monopolista tiene pérdidas',
  'Porque hay errores de cálculo',
  'Parte del excedente pasa al productor (beneficio); solo el triángulo de las unidades no producidas se pierde para todos.')
C('Una empresa competitiva tiene costes marginales que bajan al principio y luego suben. ¿En qué tramo produce si maximiza beneficios?',
  'En el tramo creciente del coste marginal',
  'En el tramo decreciente del coste marginal',
  'Donde el coste marginal es mínimo',
  'Donde el coste medio es máximo',
  'Si P = CMg en el tramo decreciente, las unidades siguientes cuestan menos que el precio: producirlas aumenta el beneficio. Ese punto es un mínimo, no un máximo.')
C('¿Qué barrera de entrada es más relevante en la gestión de residuos peligrosos?',
  'Las autorizaciones administrativas y las grandes inversiones exigidas',
  'La lealtad de los clientes a una marca',
  'La ausencia de demanda',
  'Los precios bajos del mercado',
  'Licencias, requisitos técnicos y costes fijos altos limitan el número de gestores.')
C('Si una empresa competitiva tiene ingresos que cubren los costes variables pero no los fijos:',
  'Sigue produciendo a corto plazo y saldrá a largo plazo si la situación persiste',
  'Cierra inmediatamente',
  'Obtiene beneficio económico positivo',
  'Debe aumentar la producción hasta cubrir el coste fijo',
  'Producir le permite pagar parte del coste fijo; a largo plazo debe cubrirlo todo.')
C('¿Qué significa que la oferta de mercado a largo plazo sea horizontal en una industria de costes constantes?',
  'Que la entrada de empresas mantiene el precio en el mínimo del coste medio aunque crezca la demanda',
  'Que la cantidad no puede cambiar',
  'Que el precio cambia mucho con la demanda',
  'Que hay una sola empresa',
  'Si los costes no cambian al entrar empresas, el precio a largo plazo es constante.')
C('Un impuesto ambiental fijo anual (independiente de la producción) se aplica a cada empresa competitiva. ¿Qué efecto tiene a corto y largo plazo?',
  'A corto plazo no cambia la producción de cada empresa; a largo plazo algunas salen y sube el precio',
  'A corto plazo reduce la producción de todas',
  'No tiene ningún efecto a ningún plazo',
  'Reduce las emisiones por unidad producida',
  'Un coste fijo no altera el CMg, pero eleva el CMe: a largo plazo provoca salidas.')
C('¿Por qué un impuesto fijo anual no incentiva a reducir las emisiones por unidad?',
  'Porque se paga lo mismo contamine mucho o poco',
  'Porque es demasiado alto',
  'Porque lo pagan los consumidores',
  'Porque reduce el coste marginal',
  'El incentivo a reducir requiere que pagar dependa de lo que se emite.')
N('Una empresa competitiva tiene CMg = 2q y el precio es 40. Se le impone una tasa de 8 € por unidad producida. ¿Cuánto reduce su producción?',
  '4 unidades', '8 unidades', '16 unidades', '2 unidades',
  'Antes: 40 = 2q → q = 20. Ahora 40 − 8 = 2q → q = 16.', 20 - 16)
C('En un mercado competitivo, ¿quién decide el precio?',
  'Ninguna empresa individual: resulta de la oferta y la demanda agregadas',
  'La empresa más grande',
  'El Estado',
  'Los consumidores con más renta',
  'Cada empresa es demasiado pequeña para influir en el precio.')
C('¿Qué afirmación sobre las economías de escala y el medio ambiente es correcta?',
  'Pueden reducir costes y emisiones por unidad, pero también concentrar impactos en un lugar',
  'Siempre reducen el impacto ambiental total',
  'Siempre aumentan la contaminación',
  'No tienen relación con el impacto ambiental',
  'Una gran planta puede ser más eficiente y, a la vez, crear un punto caliente de contaminación local.')
C('¿Qué ocurre si una empresa monopolista recibe una subvención por unidad igual a la diferencia entre el precio y su ingreso marginal en la cantidad de competencia?',
  'Produce la cantidad eficiente de competencia, aunque mantiene un beneficio',
  'Sube el precio',
  'Reduce la cantidad',
  'Cierra',
  'La subvención corrige la infraproducción del monopolio, a costa de fondos públicos.')
