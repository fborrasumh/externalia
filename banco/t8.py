from base import C, N
# Tema 8 · Instrumentos de política ambiental (62)

N('Dos empresas deben reducir 30 t de emisiones entre las dos. Sus costes marginales de reducción son CMg_A = 2x y CMg_B = 4x. ¿Cuántas toneladas reduce A en el reparto de mínimo coste?',
  '20 t', '15 t', '10 t', '30 t',
  'Se igualan los costes marginales: 2x_A = 4x_B y x_A + x_B = 30 → x_A = 20, x_B = 10.', 20)
N('Con CMg_A = 2x y CMg_B = 4x y una reducción total de 30 t, ¿qué impuesto por tonelada lograría ese reparto de mínimo coste?',
  '40 €/t', '30 €/t', '20 €/t', '60 €/t',
  'Cada empresa reduce hasta que su CMg iguala el impuesto: 2 · 20 = 4 · 10 = 40.', 40)
N('Con CMg_A = 2x y CMg_B = 4x, ¿cuál es el coste total de reducir 30 t al mínimo coste?',
  '600 €', '675 €', '1200 €', '400 €',
  'Coste de A: ½ · 2 · 20² = 400. Coste de B: ½ · 4 · 10² = 200. Total 600.', 400 + 200)
N('Con CMg_A = 2x y CMg_B = 4x, ¿cuánto cuesta en total obligar a cada empresa a reducir 15 t?',
  '675 €', '600 €', '450 €', '900 €',
  'A: ½ · 2 · 225 = 225. B: ½ · 4 · 225 = 450. Total 675, 75 € más que el reparto eficiente.', 225 + 450)
C('¿Por qué una norma que obliga a todas las empresas a reducir lo mismo suele ser más cara que un impuesto para el mismo objetivo?',
  'Porque no aprovecha que reducir cuesta menos a unas empresas que a otras',
  'Porque las normas tienen costes administrativos nulos',
  'Porque el impuesto reduce más las emisiones',
  'Porque las normas no se pueden cumplir',
  'Con reparto uniforme, los costes marginales difieren entre empresas: reasignar reducciones abarataría el total.')
C('¿Qué necesita saber el regulador para fijar un impuesto que alcance el reparto de mínimo coste?',
  'Solo el tipo impositivo: cada empresa elige su reducción, aunque para acertar con el total necesita conocer los costes agregados',
  'El coste marginal de cada empresa por separado',
  'Nada, el reparto siempre es eficiente',
  'El beneficio de cada empresa',
  'El impuesto garantiza la igualdad de costes marginales; la cantidad total resultante es incierta.')
N('Una empresa emite 40 t y su coste marginal de reducción es 3x €/t. Se le aplica un impuesto de 30 € por tonelada emitida. ¿Cuántas toneladas reduce?',
  '10 t', '30 t', '40 t', '3 t',
  'Reduce mientras reducir cueste menos que el impuesto: 3x = 30 → x = 10.', 10)
N('La empresa anterior (40 t, CMgR = 3x, impuesto de 30 €/t) minimiza costes. ¿Cuánto paga en impuestos?',
  '900 €', '1200 €', '300 €', '1050 €',
  'Sigue emitiendo 30 t: 30 · 30 = 900 €.', 30 * 30)
N('¿Cuál es el coste total para la empresa anterior (40 t, CMgR = 3x, impuesto de 30 €/t)?',
  '1050 €', '900 €', '1200 €', '150 €',
  'Coste de reducir: ½ · 30 · 10 = 150. Impuesto: 900. Total 1050, menos que los 1200 que pagaría sin reducir.', 150 + 900)
N('Una empresa emite 30 t, su CMgR es 5x €/t y el precio del permiso es 50 €/t. Recibe 15 permisos gratis. ¿Cuántas toneladas reduce?',
  '10 t', '15 t', '5 t', '30 t',
  'Reduce hasta que 5x = 50 → x = 10, sea cual sea su asignación inicial.', 10)
N('La empresa anterior (30 t, CMgR = 5x, precio 50 €/t, 15 permisos gratis), ¿cuántos permisos compra en el mercado?',
  '5', '15', '10', '0',
  'Emite 30 − 10 = 20 t y tiene 15 permisos: compra 5.', 20 - 15)
N('La empresa anterior (30 t, CMgR = 5x, precio 50 €/t, 15 permisos gratis), ¿cuál es su coste total?',
  '500 €', '250 €', '750 €', '1000 €',
  'Reducir: ½ · 50 · 10 = 250. Comprar 5 permisos: 250. Total 500.', 250 + 250)
C('Si la empresa anterior hubiera recibido 25 permisos gratis en lugar de 15, ¿qué cambiaría?',
  'Su reducción sería la misma (10 t); vendería 5 permisos en lugar de comprarlos',
  'Reduciría menos, porque tiene más permisos',
  'Reduciría más',
  'No participaría en el mercado',
  'El reparto inicial cambia quién gana dinero, no las decisiones de reducción: cada uno compara su CMg con el precio.')
C('¿En qué se diferencian un impuesto y un mercado de permisos ante la incertidumbre sobre los costes de reducción?',
  'El impuesto fija el precio y deja incierta la cantidad; los permisos fijan la cantidad y dejan incierto el precio',
  'Ambos fijan la cantidad',
  'Ambos fijan el precio',
  'El impuesto fija la cantidad y los permisos el precio',
  'Es el núcleo de la comparación de Weitzman (1974).')
C('Según Weitzman, ¿cuándo es preferible un impuesto a los permisos si los costes de reducción son inciertos?',
  'Cuando el daño marginal es relativamente plano y los costes marginales de reducción son muy pendientes',
  'Cuando el daño marginal es muy pendiente',
  'Cuando hay un umbral ecológico peligroso',
  'Nunca',
  'Si equivocarse en la cantidad apenas cambia el daño, conviene fijar el precio y evitar sobrecostes.')
C('Un contaminante tiene un umbral a partir del cual los daños se disparan. ¿Qué instrumento conviene, según Weitzman?',
  'Permisos o límites de cantidad, que garantizan no superar el umbral',
  'Un impuesto, que deja la cantidad incierta',
  'Subvenciones a la reducción',
  'Ningún instrumento',
  'Con daño marginal muy pendiente, el error en la cantidad sale caro: hay que fijarla.')
C('¿Por qué un impuesto sobre emisiones proporciona incentivos dinámicos a innovar?',
  'Porque la empresa paga por cada tonelada que sigue emitiendo, y una tecnología mejor reduce esa factura',
  'Porque se recauda dinero para investigación',
  'Porque fija una tecnología obligatoria',
  'Porque reduce el precio de la energía',
  'Con una norma, una vez cumplida, no hay premio por mejorar; con el impuesto, siempre lo hay.')
C('¿Qué es la hipótesis del doble dividendo?',
  'Que un impuesto ambiental mejora el medio ambiente y, usando la recaudación para reducir impuestos distorsionantes, también la eficiencia del sistema fiscal',
  'Que las empresas ganan dos veces con los impuestos ambientales',
  'Que los consumidores pagan el impuesto dos veces',
  'Que el impuesto recauda el doble de lo previsto',
  'La versión débil (mejor que devolverlo en bloque) es aceptada; la fuerte (ganancia neta de empleo o eficiencia) es discutida.')
C('Un impuesto al carbono resulta regresivo. ¿Qué opción mantiene el incentivo ambiental y corrige el reparto?',
  'Devolver parte de la recaudación a los hogares en una cantidad fija por persona',
  'Eximir del impuesto a los combustibles que usan los hogares pobres',
  'Reducir el tipo del impuesto a la mitad',
  'Sustituirlo por una subvención',
  'Un pago fijo no depende de cuánto se consume: el precio marginal sigue incentivando a reducir.')
C('¿Por qué la recaudación de un impuesto ambiental eficaz tiende a disminuir con el tiempo?',
  'Porque la base imponible (las emisiones) se reduce a medida que el impuesto cumple su objetivo',
  'Porque las empresas dejan de pagar',
  'Porque el tipo baja automáticamente',
  'Porque la inflación lo reduce',
  'Si se cuenta con esa recaudación para gastos permanentes, puede crear un conflicto de objetivos.')
C('¿Qué ventaja tiene subastar los permisos de emisión frente a regalarlos?',
  'Genera ingresos públicos y evita beneficios extraordinarios para las empresas que reciben permisos gratis',
  'Reduce más las emisiones con el mismo techo',
  'Hace que el precio sea más bajo',
  'Elimina la necesidad de controlar las emisiones',
  'Con el mismo techo, la reducción es la misma; cambia quién se queda con el valor de los permisos.')
C('En la primera fase del RCDE UE (2005-2007), el precio de los permisos se hundió. ¿Por qué?',
  'Se asignaron demasiados permisos gratuitos respecto a las emisiones reales',
  'Las empresas redujeron todas sus emisiones',
  'Se subastaron todos los permisos',
  'El techo era muy estricto',
  'Con exceso de oferta, el precio tiende a cero y desaparece el incentivo. Se corrigió con techos más estrictos y la reserva de estabilidad.')
C('¿Qué es la reserva de estabilidad del mercado del RCDE UE?',
  'Un mecanismo que retira permisos cuando hay excedente en el mercado para sostener el precio',
  'Un fondo para compensar a las empresas',
  'Un precio mínimo fijado por ley',
  'Una lista de empresas exentas',
  'Ajusta la oferta de permisos en función del excedente acumulado.')
C('¿Qué problema de los mercados de permisos son los «puntos calientes»?',
  'La concentración de emisiones en zonas donde las empresas compran permisos, con daños locales altos',
  'El aumento de las temperaturas',
  'El precio demasiado bajo de los permisos',
  'La venta de permisos falsos',
  'Si el daño depende de dónde se emite, el comercio puede empeorar la calidad local aunque el total se cumpla.')
C('¿Para qué contaminantes es más adecuado un mercado de permisos sin restricciones geográficas?',
  'Para los que se mezclan uniformemente, como el CO₂, cuyo daño no depende de dónde se emite',
  'Para los contaminantes tóxicos locales',
  'Para el ruido',
  'Para los vertidos a un río concreto',
  'Con contaminantes locales, haría falta ajustar por la ubicación (zonas o tasas de intercambio).')
C('¿Qué riesgo tiene subvencionar a las empresas por cada tonelada de contaminación que reducen?',
  'Aumentan los beneficios del sector, pueden entrar o mantenerse más empresas y las emisiones totales pueden no bajar',
  'Las empresas no reducen nada',
  'La subvención se convierte en impuesto',
  'Las empresas reducen demasiado',
  'El incentivo marginal es como el del impuesto, pero el efecto sobre el número de empresas va en sentido contrario.')
C('¿Por qué una subvención a la reducción contradice el principio de quien contamina paga?',
  'Porque paga el contribuyente, no el que contamina',
  'Porque la paga el consumidor',
  'Porque reduce la contaminación',
  'No lo contradice',
  'Implícitamente reconoce a la empresa el derecho a contaminar y le paga por no hacerlo.')
C('¿Cómo funciona un sistema de depósito, devolución y retorno de envases?',
  'Se paga un depósito al comprar que se recupera al devolver el envase: combina impuesto y subvención',
  'Se prohíben los envases de un solo uso',
  'Se cobra una tasa a los fabricantes',
  'Los ayuntamientos recogen los envases gratis',
  'Incentiva la devolución y es útil cuando el abandono ilegal es difícil de vigilar.')
C('¿Qué ventaja tiene el depósito-reembolso frente a un impuesto sobre el vertido ilegal?',
  'No exige detectar a quien vierte: basta con premiar la devolución',
  'Es más barato de gestionar en todos los casos',
  'Elimina la necesidad de reciclar',
  'Lo paga el Estado',
  'Vigilar los vertidos difusos es muy caro; el depósito traslada el incentivo al momento de la compra.')
C('¿Qué es una norma tecnológica, como la exigencia de las mejores técnicas disponibles (MTD)?',
  'Una regulación que obliga a usar determinadas tecnologías o niveles de emisión asociados a ellas',
  'Un impuesto sobre la tecnología',
  'Un mercado de tecnologías limpias',
  'Una subvención a la investigación',
  'Garantiza un nivel mínimo, pero puede frenar soluciones alternativas más baratas.')
C('¿En qué caso suele preferirse la regulación directa a los instrumentos de mercado?',
  'Con sustancias muy peligrosas o cuando el control de las emisiones individuales es difícil',
  'Cuando hay muchas empresas con costes muy distintos',
  'Cuando se busca recaudar dinero',
  'Cuando el daño marginal es plano',
  'Si el riesgo es inaceptable o no se pueden medir las emisiones, la prohibición o la norma técnica son más adecuadas.')
C('¿Qué es un acuerdo voluntario en política ambiental?',
  'Un compromiso entre empresas y administración para mejorar el comportamiento ambiental más allá de lo exigido',
  'Una ley que las empresas pueden incumplir',
  'Un impuesto que se paga voluntariamente',
  'Un permiso de emisión gratuito',
  'Su eficacia depende de la amenaza de regulación y del seguimiento; a veces solo recogen lo que se haría igualmente.')
C('¿Qué diferencia hay entre EMAS e ISO 14001?',
  'Ambos son sistemas de gestión ambiental voluntarios; EMAS exige además una declaración ambiental pública verificada',
  'ISO 14001 es obligatoria en la UE',
  'EMAS es una ecoetiqueta de producto',
  'No hay diferencia',
  'EMAS es un reglamento europeo con más requisitos de transparencia.')
C('¿Qué aporta una ecoetiqueta como la Etiqueta Ecológica de la UE?',
  'Información verificada que permite a los consumidores premiar productos con menor impacto',
  'Un permiso para contaminar',
  'Un precio mínimo garantizado',
  'Una exención fiscal automática',
  'Reduce la información asimétrica y crea demanda de productos limpios.')
C('¿Qué condición es necesaria para que un mercado de permisos funcione bien?',
  'Medición y control fiables de las emisiones de cada participante',
  'Que todos los permisos sean gratuitos',
  'Que haya una sola empresa',
  'Que el precio lo fije el Estado',
  'Sin control fiable, se emite más de lo permitido y el techo pierde sentido.')
C('¿Qué es la «banca» de permisos?',
  'Poder guardar permisos no usados para años futuros',
  'Depositar el dinero de la subasta en un banco',
  'Prestar permisos a otras empresas con interés',
  'Que los bancos compren permisos',
  'Da flexibilidad temporal y suaviza el precio.')
C('¿Qué ocurre con el precio de los permisos de emisión si una recesión reduce la producción industrial?',
  'Baja, porque la demanda de permisos cae con un techo fijo',
  'Sube, porque hay menos empresas',
  'No cambia',
  'Se fija por ley',
  'Es una de las críticas: en crisis, el precio cae y el incentivo a invertir en tecnologías limpias se debilita.')
C('¿Qué ventaja tiene un precio mínimo en la subasta de permisos?',
  'Mantiene un incentivo mínimo a reducir y da estabilidad a las inversiones',
  'Hace que las emisiones sean cero',
  'Elimina la necesidad de un techo',
  'Reduce los ingresos públicos',
  'Combina rasgos de impuesto (precio mínimo) y de permisos (techo).')
N('Un impuesto de 20 € por tonelada reduce las emisiones de un sector de 1000 a 800 t. ¿Cuánto recauda?',
  '16.000 €', '20.000 €', '4000 €', '200 €',
  'Se paga por las toneladas que siguen emitiéndose: 20 · 800.', 20 * 800)
N('En el sector anterior, los costes marginales de reducción son lineales (de 0 a 20 €/t en las 200 t reducidas). ¿Cuál es el coste total de reducir?',
  '2000 €', '4000 €', '16.000 €', '1000 €',
  'Área bajo el coste marginal: ½ · 200 · 20 = 2000 €.', 0.5 * 200 * 20)
C('El coste total para el sector anterior es 18.000 € (2000 de reducción y 16.000 de impuesto). ¿Qué parte es un coste para la sociedad?',
  'Solo los 2000 € de reducción: los 16.000 € son una transferencia al Estado',
  'Los 18.000 €',
  'Solo los 16.000 € del impuesto',
  'Nada, porque las emisiones bajan',
  'El impuesto pasa de las empresas al sector público; no consume recursos reales.')
C('¿Qué ocurre con los permisos de emisión gratuitos cuando las empresas trasladan su valor a los precios?',
  'Pueden obtener beneficios extraordinarios: cobran a los clientes un coste que no han pagado',
  'Las empresas pierden dinero',
  'Los precios bajan',
  'No ocurre nada',
  'El permiso tiene coste de oportunidad (podría venderse); por eso se repercute aunque se haya recibido gratis.')
N('Una central eléctrica recibió gratis 100.000 permisos. El precio de mercado es 80 €/t. ¿Cuál es el coste de oportunidad de usarlos?',
  '8.000.000 €', '0 €', '80.000 €', '800.000 €',
  'Podría venderlos: usarlos tiene un coste de oportunidad de 100.000 · 80 €.', 100000 * 80)
C('¿Qué instrumento incentiva directamente a reducir el uso de un fertilizante nitrogenado que contamina acuíferos de forma difusa?',
  'Un impuesto sobre el fertilizante (un insumo relacionado con la contaminación)',
  'Un impuesto sobre las emisiones medidas en cada finca',
  'Un mercado de permisos de vertido por finca',
  'Una norma de emisión en la chimenea',
  'Con contaminación difusa no se puede medir lo que emite cada finca; se grava un insumo asociado.')
C('¿Qué limitación tiene gravar un insumo en lugar de las emisiones?',
  'No premia otras formas de reducir el daño, como aplicar el fertilizante en el momento adecuado',
  'Siempre es más caro de gestionar',
  'No cambia el comportamiento',
  'Es ilegal en la UE',
  'Grava el uso aunque se haga sin daño: es una aproximación imperfecta.')
C('¿Qué ventaja tiene combinar un impuesto al carbono con permisos en sectores distintos?',
  'Cubrir sectores donde los permisos son difíciles (transporte, edificios) sin duplicar costes en los mismos emisores',
  'Recaudar el doble a los mismos emisores',
  'Eliminar la necesidad de controlar emisiones',
  'Reducir las emisiones a cero',
  'La UE amplió el comercio de derechos a edificios y transporte (RCDE 2), mientras otros sectores tienen impuestos.')
C('¿Qué riesgo existe si una empresa domina el mercado de permisos de emisión?',
  'Puede manipular el precio acaparando o vendiendo permisos, alejando el resultado del mínimo coste',
  'El mercado se vuelve más eficiente',
  'Las emisiones aumentan por encima del techo',
  'Ninguno',
  'El poder de mercado rompe la igualdad de costes marginales.')
C('¿Qué es un sistema de bonus-malus en la fiscalidad de vehículos?',
  'Gravar los vehículos más contaminantes y bonificar los menos, a menudo con recaudación neutra',
  'Una multa por exceso de velocidad',
  'Un permiso de circulación',
  'Una subvención a todos los vehículos nuevos',
  'Ejemplo francés: un impuesto en función del CO₂ que financia ayudas a los vehículos limpios.')
C('¿Qué efecto tienen las zonas de bajas emisiones de las ciudades como instrumento?',
  'Son regulación directa (restricción de acceso) que mejora la calidad del aire local, con costes para quienes no pueden cambiar de vehículo',
  'Son un impuesto pigouviano puro',
  'Son un mercado de permisos',
  'No tienen efectos sobre la calidad del aire',
  'Su equidad depende de las alternativas de transporte y de las ayudas a la renovación.')
C('Un peaje urbano varía según la hora. ¿Qué instrumento es y qué corrige?',
  'Un precio que internaliza la congestión y la contaminación, más alto cuando el coste externo es mayor',
  'Una norma de calidad del aire',
  'Una subvención al transporte público',
  'Un impuesto fijo anual',
  'El coste externo de un coche más depende de la congestión, que varía con la hora.')
C('¿Qué tipo de instrumento es la compra de terrenos por el Estado para crear una reserva natural?',
  'Provisión pública', 'Instrumento de mercado', 'Acuerdo voluntario', 'Responsabilidad ambiental',
  'El Estado provee directamente el bien público (conservación).')
C('¿Qué son los pagos por servicios ambientales (PSA)?',
  'Pagos a propietarios por mantener usos del suelo que generan servicios ecosistémicos',
  'Multas a quienes destruyen ecosistemas',
  'Impuestos a los visitantes de espacios naturales',
  'Permisos para talar',
  'Ejemplo: pagos a agricultores aguas arriba para conservar bosques que protegen el agua de una ciudad.')
C('¿Qué riesgo tienen los pagos por servicios ambientales?',
  'Pagar por conservaciones que se habrían hecho igualmente (falta de adicionalidad)',
  'Que nadie quiera cobrarlos',
  'Que aumenten la contaminación',
  'Que sean un impuesto encubierto',
  'La adicionalidad es clave: el pago debe cambiar el comportamiento.')
C('¿Qué problema plantea un impuesto ambiental aplicado solo en un país en un sector con mucho comercio internacional?',
  'Pérdida de competitividad y posibles fugas de producción y emisiones a otros países',
  'Ninguno',
  'Reducción automática de las emisiones globales',
  'Aumento de las exportaciones',
  'Se compensa con ajustes en frontera, asignación gratuita temporal o acuerdos internacionales.')
C('¿Qué afirmación sobre la elección de instrumentos es más correcta?',
  'No hay un instrumento óptimo para todo: depende del contaminante, la información, el control y los objetivos de reparto',
  'Los impuestos siempre son mejores que las normas',
  'Las normas siempre son mejores que los instrumentos de mercado',
  'Los acuerdos voluntarios bastan en todos los casos',
  'En la práctica se combinan (policy mix).')
N('Tres empresas emiten 100 t cada una. Sus CMgR son 1x, 2x y 4x €/t. El regulador fija un impuesto de 40 €/t. ¿Cuántas toneladas se reducen en total?',
  '70 t', '120 t', '30 t', '60 t',
  'Cada una reduce hasta CMg = 40: 40, 20 y 10 t. Total 70 t.', 40 + 20 + 10)
N('Con los mismos datos (CMgR de 1x, 2x y 4x), ¿qué impuesto lograría una reducción total de 105 t?',
  '60 €/t', '35 €/t', '105 €/t', '40 €/t',
  'Con impuesto t, la reducción total es t + t/2 + t/4 = 1,75t. 1,75t = 105 → t = 60.', 105 / 1.75)
C('¿Por qué el regulador del caso anterior necesita conocer la suma de los costes marginales para fijar un impuesto que alcance exactamente 105 t?',
  'Porque, si se equivoca en los costes, la reducción obtenida será distinta del objetivo',
  'Porque cada empresa necesita saber su propio coste',
  'Porque el impuesto debe ser distinto para cada empresa',
  'No lo necesita: el impuesto siempre logra el objetivo',
  'Con permisos por 300 − 105 = 195 t, la cantidad estaría garantizada sin conocer los costes.')
C('¿Qué consecuencia tiene que un mercado de permisos fije un techo demasiado generoso?',
  'El precio cae y las empresas apenas tienen incentivo a reducir',
  'Las emisiones se reducen más',
  'El precio sube mucho',
  'El mercado se cierra automáticamente',
  'El techo determina la ambición; un mal techo no se corrige con el comercio.')
C('Un gobierno sustituye una subvención a la compra de calderas de gas por una a bombas de calor. ¿Qué tipo de cambio es?',
  'Una reorientación de incentivos económicos hacia tecnologías más limpias',
  'Un impuesto pigouviano',
  'Una norma de emisión',
  'Un mercado de permisos',
  'Las subvenciones también pueden ser perjudiciales o beneficiosas según lo que financien.')
C('¿Qué ventaja tiene una tasa de residuos de «pago por generación» frente a una tasa fija?',
  'Premia a los hogares que reducen y separan, porque pagan menos',
  'Recauda siempre más',
  'Elimina los residuos',
  'Es más fácil de gestionar',
  'Su riesgo es el vertido ilegal, que exige control.')
