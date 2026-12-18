from base import C, N
# Tema 9 · Evaluación de políticas ambientales (56)

N('Un proyecto de restauración cuesta 100 (miles de €) hoy y da beneficios de 30 al final de cada uno de los 4 años siguientes. Con una tasa de descuento del 5 %, ¿cuál es su VAN?',
  '6,38', '20', '−4,90', '13,62',
  'VA de los beneficios = 30 · [1 − 1,05⁻⁴]/0,05 = 106,38. VAN = 106,38 − 100.', 30 * (1 - 1.05 ** -4) / 0.05 - 100)
N('El mismo proyecto (coste 100 hoy, 30 al año durante 4 años) con una tasa de descuento del 10 %, ¿qué VAN tiene?',
  '−4,90', '6,38', '20', '−10',
  'VA de los beneficios = 30 · [1 − 1,1⁻⁴]/0,1 = 95,10. El proyecto deja de ser rentable.', 30 * (1 - 1.1 ** -4) / 0.1 - 100)
C('El proyecto anterior tiene VAN positivo al 5 % y negativo al 10 %. ¿Qué se puede decir de su TIR?',
  'Está entre el 5 % y el 10 %',
  'Es menor que el 5 %',
  'Es mayor que el 10 %',
  'No existe',
  'La TIR es la tasa que anula el VAN; como el VAN cambia de signo entre ambas tasas, está entre ellas (en torno al 7,7 %).')
N('Un daño climático de 1.000.000 € se producirá dentro de 50 años. ¿Cuál es su valor actual con una tasa de descuento del 2 %?',
  '371.528 €', '87.204 €', '1.000.000 €', '20.000 €',
  '1.000.000/1,02⁵⁰ ≈ 371.528 €.', 1e6 / 1.02 ** 50)
N('El mismo daño de 1.000.000 € dentro de 50 años, con una tasa del 5 %, ¿qué valor actual tiene?',
  '87.204 €', '371.528 €', '50.000 €', '952.381 €',
  '1.000.000/1,05⁵⁰ ≈ 87.204 €. La tasa elegida cambia la valoración más de cuatro veces.', 1e6 / 1.05 ** 50)
C('¿Qué efecto tiene una tasa de descuento alta en la evaluación de proyectos ambientales a largo plazo?',
  'Resta peso a los beneficios y daños lejanos: penaliza la conservación y favorece trasladar costes al futuro',
  'Favorece los proyectos con beneficios lejanos',
  'No influye en la decisión',
  'Aumenta el valor actual de los beneficios futuros',
  'Por eso la elección de la tasa es central en la economía del cambio climático.')
N('Según la regla de Ramsey, r = δ + η · g. Si la impaciencia pura es δ = 0,1 %, la elasticidad de la utilidad marginal es η = 1 y el crecimiento per cápita g = 1,3 %, ¿cuál es la tasa de descuento?',
  '1,4 %', '1,3 %', '0,1 %', '2,6 %',
  'r = 0,1 + 1 · 1,3 = 1,4 %. Son parámetros cercanos a los del informe Stern (2006).', 0.1 + 1 * 1.3)
N('Con la regla de Ramsey y δ = 1,5 %, η = 2 y g = 2 %, ¿cuál es la tasa de descuento?',
  '5,5 %', '3,5 %', '4 %', '1,5 %',
  'r = 1,5 + 2 · 2 = 5,5 %. Con una tasa así, los daños climáticos lejanos pesan muy poco.', 1.5 + 2 * 2)
C('¿Qué parámetro de la regla de Ramsey es una decisión ética más que una estimación empírica?',
  'La tasa de impaciencia pura (δ), que mide cuánto se descuenta el bienestar futuro solo por ser futuro',
  'La tasa de crecimiento (g)',
  'El tipo de interés de los bonos',
  'La inflación',
  'Muchos autores sostienen que δ debería ser casi cero entre generaciones.')
C('¿Por qué se proponen tasas de descuento decrecientes con el horizonte temporal?',
  'Por la incertidumbre sobre la tasa futura: la media de los factores de descuento equivale a una tasa que cae con el tiempo',
  'Para favorecer los proyectos a corto plazo',
  'Porque la inflación baja con el tiempo',
  'Porque lo exige la regla de Hotelling',
  'El Reino Unido y Francia usan tasas decrecientes para proyectos muy largos.')
N('Un proyecto tiene beneficios con valor actual de 150 y costes con valor actual de 100. ¿Cuál es su ratio beneficio/coste?',
  '1,5', '50', '0,67', '2,5',
  '150/100 = 1,5 > 1, equivalente a VAN positivo (50).', 1.5)
C('Dos proyectos excluyentes: A tiene VAN 10 y ratio B/C 2; B tiene VAN 40 y ratio B/C 1,3. ¿Cuál debe elegirse?',
  'B, porque tiene mayor VAN',
  'A, porque tiene mayor ratio beneficio/coste',
  'Ambos',
  'Ninguno',
  'Con proyectos excluyentes, el criterio es el VAN; el ratio favorece a los proyectos pequeños.')
C('¿Por qué la TIR no sirve para elegir entre proyectos de distinto tamaño?',
  'Porque un proyecto pequeño puede tener una TIR alta y aportar menos valor total que otro grande',
  'Porque no se puede calcular',
  'Porque siempre es igual a la tasa de descuento',
  'Porque solo sirve para proyectos privados',
  'La TIR es una rentabilidad relativa; el VAN mide el valor absoluto generado.')
C('¿Qué problema tiene la TIR cuando los flujos cambian de signo varias veces (por ejemplo, un coste de desmantelamiento al final)?',
  'Puede haber varias TIR o ninguna',
  'La TIR siempre es cero',
  'La TIR coincide con el VAN',
  'No hay problema',
  'Proyectos con costes finales (cierre de minas, centrales nucleares) presentan este problema.')
N('Una reforestación da 10.000 € al año para siempre. Con una tasa de descuento del 4 %, ¿cuál es su valor actual?',
  '250.000 €', '400.000 €', '40.000 €', '10.000 €',
  'Renta perpetua: 10.000/0,04 = 250.000 €.', 10000 / 0.04)
C('Un análisis compara las emisiones de un sector antes y después de una política y atribuye toda la reducción a ella. ¿Qué error comete?',
  'Confunde «antes y después» con «con y sin»: otros factores (crisis, precios) pudieron reducirlas',
  'Ninguno',
  'Usa una tasa de descuento demasiado alta',
  'No valora los beneficios',
  'Para medir el efecto hay que estimar el contrafactual: lo que habría ocurrido sin la política.')
N('Las emisiones de un sector eran 100 kt. Sin la política, se estima que habrían llegado a 110 kt; con ella, quedaron en 95 kt. ¿Cuál es el efecto de la política?',
  '15 kt', '5 kt', '10 kt', '95 kt',
  'El efecto es la diferencia con el contrafactual (110 − 95), no con la situación inicial (100 − 95).', 110 - 95)
N('Una región aplicó una tasa de vertidos y su contaminación pasó de 100 a 80 unidades. En una región comparable sin tasa, pasó de 100 a 90. Según el método de diferencias en diferencias, ¿cuál es el efecto de la tasa?',
  '−10 unidades', '−20 unidades', '−30 unidades', '0 unidades',
  '(80 − 100) − (90 − 100) = −20 − (−10) = −10. Parte de la caída se habría producido igualmente.', -20 - (-10))
C('¿Qué supuesto requiere el método de diferencias en diferencias?',
  'Que, sin la política, ambas regiones habrían seguido tendencias paralelas',
  'Que ambas regiones tengan el mismo nivel inicial',
  'Que la política se aplique en las dos regiones',
  'Que no haya variación en el tiempo',
  'Si las tendencias previas difieren, el efecto estimado está sesgado.')
C('En un análisis coste-beneficio social, un proyecto paga 1 millón de euros en impuestos. ¿Cómo se trata?',
  'Como una transferencia: no es un coste para la sociedad en su conjunto',
  'Como un coste social de 1 millón',
  'Como un beneficio de 1 millón',
  'Se duplica para tener en cuenta su efecto',
  'Los impuestos pasan de unos agentes a otros; no consumen recursos.')
N('Un proyecto contrata trabajadores por 500.000 € en salarios. Estaban desempleados y su coste de oportunidad se estima en el 60 % del salario. ¿Qué coste social de mano de obra se usa en el ACB?',
  '300.000 €', '500.000 €', '200.000 €', '0 €',
  'Se usa el precio sombra: 0,6 · 500.000.', 0.6 * 500000)
C('¿Por qué no se debe valorar el trabajo de desempleados a su salario de mercado en un ACB social?',
  'Porque su coste de oportunidad para la sociedad es menor: no se deja de producir otra cosa',
  'Porque su trabajo no tiene valor',
  'Porque el salario es una transferencia',
  'Porque los desempleados no pagan impuestos',
  'El coste de oportunidad incluye el valor del ocio y otras actividades, pero suele ser inferior al salario.')
C('Un proyecto tiene VAN positivo, pero perjudica gravemente a una comunidad rural. ¿Qué criterio permite aceptarlo y qué limitación tiene?',
  'Kaldor-Hicks: los ganadores podrían compensar a los perdedores, aunque no se exige que lo hagan',
  'Pareto: nadie empeora',
  'Precaución: el daño es incierto',
  'Coste-eficacia: el objetivo está fijado',
  'Por eso conviene analizar el reparto y diseñar compensaciones reales.')
N('Un proyecto da beneficios de 10 millones a los habitantes de una ciudad y causa pérdidas de 6 millones a los agricultores de la cuenca. ¿Cuál es el beneficio neto según Kaldor-Hicks?',
  '4 millones', '16 millones', '−6 millones', '10 millones',
  '10 − 6 = 4 > 0: los ganadores podrían compensar a los perdedores y seguir ganando.', 10 - 6)
C('¿En qué caso es preferible el análisis coste-eficacia al coste-beneficio?',
  'Cuando el objetivo ya está fijado (por ley o acuerdo) y los beneficios son difíciles de monetizar',
  'Cuando se quiere saber si un proyecto merece la pena',
  'Cuando todos los efectos tienen precio de mercado',
  'Nunca',
  'Compara el coste por unidad de resultado, sin juzgar si el objetivo es adecuado.')
N('La medida A cuesta 2 millones de euros y evita 40.000 t de CO₂; la medida B cuesta 1,5 millones y evita 25.000 t. ¿Cuál es el coste por tonelada de la medida más coste-eficaz?',
  '50 €/t', '60 €/t', '75 €/t', '40 €/t',
  'A: 2.000.000/40.000 = 50 €/t. B: 1.500.000/25.000 = 60 €/t. A es más coste-eficaz.', 2e6 / 40000)
C('¿Qué limitación tiene el análisis coste-eficacia?',
  'No dice si el objetivo merece su coste; solo cómo alcanzarlo de la forma más barata',
  'No permite comparar alternativas',
  'Exige monetizar todos los beneficios',
  'Solo sirve para proyectos privados',
  'Si el objetivo está mal elegido, la alternativa más barata para alcanzarlo sigue siendo un mal resultado.')
C('¿Qué aporta el análisis multicriterio frente al ACB?',
  'Permite comparar alternativas según varios criterios sin reducirlos todos a dinero',
  'Elimina los juicios de valor',
  'Da siempre el mismo resultado que el ACB',
  'No necesita información',
  'Su resultado depende de los pesos de los criterios, que conviene hacer explícitos.')
C('¿En qué se diferencia la evaluación de impacto ambiental (EIA) del análisis coste-beneficio?',
  'La EIA es un procedimiento administrativo para identificar y corregir impactos; no compara costes y beneficios en dinero',
  'La EIA valora en euros todos los impactos',
  'Son lo mismo',
  'El ACB es obligatorio por ley para todos los proyectos',
  'En España la regula la Ley 21/2013, que incluye también la evaluación ambiental estratégica.')
C('¿Qué es la evaluación ambiental estratégica?',
  'La evaluación ambiental de planes y programas, antes de concretarse en proyectos',
  'La evaluación de las estrategias de marketing verde',
  'La evaluación de un proyecto ya construido',
  'Un sinónimo de análisis coste-beneficio',
  'Permite considerar alternativas cuando aún hay margen para cambiarlas.')
C('¿Qué mide el análisis del ciclo de vida (ACV)?',
  'Los impactos ambientales de un producto desde la extracción de materias primas hasta su eliminación',
  'La vida útil de una máquina',
  'Los costes de producción de una empresa',
  'La esperanza de vida de la población',
  'Evita trasladar impactos de una fase a otra (por ejemplo, de la fabricación al uso).')
C('Un análisis de sensibilidad muestra que el VAN de un proyecto pasa a ser negativo si los beneficios ambientales son un 10 % menores de lo estimado. ¿Qué conclusión se extrae?',
  'La decisión es frágil y depende mucho de una estimación incierta: conviene mejorarla antes de decidir',
  'El proyecto debe aprobarse',
  'El proyecto debe rechazarse',
  'El análisis de sensibilidad es irrelevante',
  'La sensibilidad indica dónde importa la incertidumbre.')
C('¿Qué es el valor de cuasiopción en decisiones con irreversibilidad?',
  'El valor de esperar a tener más información antes de tomar una decisión irreversible',
  'El precio de un derecho de emisión',
  'El valor de existencia de una especie',
  'El valor actual neto de un proyecto',
  'Si destruir un ecosistema no tiene vuelta atrás y la información mejora, conservar tiene un valor adicional.')
N('Un proyecto tiene un 80 % de probabilidad de un VAN de 50 y un 20 % de probabilidad de un VAN de −100. ¿Cuál es su VAN esperado?',
  '20', '50', '−30', '40',
  '0,8 · 50 + 0,2 · (−100) = 40 − 20 = 20.', 0.8 * 50 + 0.2 * (-100))
C('En el caso anterior, el VAN esperado es positivo, pero el escenario malo incluye la desaparición de una especie. ¿Qué enfoque puede justificar rechazarlo?',
  'La precaución o la sostenibilidad fuerte, que no aceptan compensar pérdidas irreversibles de capital natural crítico',
  'El criterio del VAN esperado',
  'El análisis coste-eficacia',
  'La regla de Hotelling',
  'El valor esperado trata igual un riesgo pequeño de catástrofe que una pérdida segura de igual valor medio.')
C('¿Qué diferencia hay entre riesgo e incertidumbre en sentido estricto?',
  'En el riesgo se conocen las probabilidades de los resultados; en la incertidumbre, no',
  'Son sinónimos',
  'La incertidumbre se refiere solo a pérdidas',
  'El riesgo solo existe en los mercados financieros',
  'Con incertidumbre profunda, el valor esperado no se puede calcular con fiabilidad.')
N('Una depuradora cuesta 5 millones hoy y 0,2 millones al año de mantenimiento durante 20 años. Con una tasa del 3 %, ¿cuál es el valor actual de sus costes?',
  '7,98 millones', '9 millones', '5 millones', '5,2 millones',
  'VA = 5 + 0,2 · [1 − 1,03⁻²⁰]/0,03 = 5 + 2,98 ≈ 7,98 millones.', 5 + 0.2 * (1 - 1.03 ** -20) / 0.03)
N('Una medida evita 1000 t de CO₂ al año durante 10 años y su coste tiene un valor actual de 500.000 €. Si las toneladas no se descuentan, ¿cuál es el coste por tonelada?',
  '50 €/t', '500 €/t', '5 €/t', '100 €/t',
  '500.000/(1000 · 10) = 50 €/t. Descontar también las toneladas daría un coste por tonelada mayor.', 500000 / 10000)
C('¿Por qué un ACB debe comparar la situación «con proyecto» y «sin proyecto» en lugar de «antes» y «después»?',
  'Porque las cosas cambian aunque no se haga el proyecto, y solo la diferencia con y sin es atribuible a él',
  'Porque el «antes» no se puede medir',
  'Porque así el VAN es siempre positivo',
  'Porque lo exige la contabilidad nacional',
  'Por ejemplo, la población o la contaminación pueden crecer igualmente.')
C('¿Qué es el coste de oportunidad social del capital en la evaluación pública?',
  'El rendimiento que ese capital obtendría en su mejor uso alternativo en la economía',
  'El tipo de interés de los depósitos bancarios',
  'El coste de construir el proyecto',
  'La inflación esperada',
  'Es uno de los enfoques para elegir la tasa de descuento social.')
C('Un estudio estima que una política de calidad del aire evita 200 muertes prematuras al año. ¿Cómo se suelen monetizar en el ACB?',
  'Con el valor de una vida estadística, que refleja la DAP por pequeñas reducciones de riesgo',
  'Con el salario medio de un año',
  'No se monetizan nunca',
  'Con el coste de los funerales',
  'No es el valor de una persona concreta, sino la DAP agregada por reducir riesgos pequeños.')
N('Si los ciudadanos están dispuestos a pagar 30 € cada uno por reducir su riesgo anual de muerte en 1 entre 100.000, ¿cuál es el valor de una vida estadística implícito?',
  '3.000.000 €', '30.000 €', '300.000 €', '30.000.000 €',
  'VVE = DAP / reducción del riesgo = 30/0,00001 = 3.000.000 €.', 30 / 0.00001)
C('¿Qué crítica recibe el uso del valor de una vida estadística?',
  'Que puede variar con la renta, lo que plantea problemas de equidad si se aplican valores distintos según el país',
  'Que siempre es cero',
  'Que no se basa en ninguna encuesta',
  'Que solo se aplica a accidentes de tráfico',
  'Por equidad, muchas evaluaciones usan un valor único para toda la población.')
C('¿Qué es la evaluación ex post de una política?',
  'La que se hace después de aplicarla para medir sus efectos reales',
  'La que se hace antes de aprobarla',
  'La que solo considera costes',
  'Un sinónimo de auditoría contable',
  'Permite aprender y corregir; requiere datos y un contrafactual creíble.')
C('¿Por qué es útil un grupo de control en la evaluación de políticas ambientales?',
  'Porque permite estimar qué habría pasado sin la política',
  'Porque reduce el coste de la política',
  'Porque aumenta las emisiones del grupo tratado',
  'Porque elimina la necesidad de datos',
  'Comparar con quienes no recibieron la política aísla su efecto de otros factores.')
C('¿Qué problema de evaluación surge si las empresas que se acogen voluntariamente a un programa ambiental ya eran las más limpias?',
  'Sesgo de selección: la diferencia con las demás no se debe al programa',
  'Sesgo hipotético',
  'Doble contabilización',
  'Efecto rebote',
  'Comparar participantes y no participantes sobrevalora el efecto del programa.')
N('Un proyecto con horizonte de 30 años da 1000 € anuales. Con una tasa del 3 %, ¿cuál es el valor actual de los beneficios?',
  '19.600 €', '30.000 €', '33.333 €', '12.000 €',
  '1000 · [1 − 1,03⁻³⁰]/0,03 ≈ 19.600 €.', 1000 * (1 - 1.03 ** -30) / 0.03)
C('¿Qué ocurre con el VAN de un proyecto si se olvida incluir un coste ambiental que no tiene precio de mercado?',
  'Se sobreestima: el proyecto parece más rentable de lo que es para la sociedad',
  'Se subestima',
  'No cambia',
  'Se hace cero',
  'Omitir lo que no tiene precio equivale a valorarlo en cero.')
C('¿Qué diferencia hay entre el análisis financiero y el análisis coste-beneficio social de un proyecto?',
  'El financiero considera los flujos de caja del promotor; el social, los costes y beneficios para toda la sociedad, incluidos los externos',
  'Son idénticos',
  'El financiero incluye las externalidades',
  'El social solo considera los ingresos públicos',
  'Un proyecto puede ser rentable para el promotor y no para la sociedad, o al revés.')
C('Un parque eólico es rentable para su promotor gracias a una subvención. ¿Cómo trata el ACB social la subvención?',
  'Como una transferencia, que no cuenta como beneficio social; cuentan los costes reales y los beneficios, como las emisiones evitadas',
  'Como un beneficio social',
  'Como un coste social doble',
  'No se considera ningún beneficio ambiental',
  'El beneficio social de la eólica está en la energía y las emisiones evitadas, no en la subvención.')
C('¿Qué es la doble contabilización en un ACB?',
  'Sumar dos veces el mismo efecto, por ejemplo, el aumento del precio del suelo y los beneficios que lo causan',
  'Contar los costes y los beneficios',
  'Usar dos tasas de descuento',
  'Repetir el análisis dos veces',
  'El precio del suelo capitaliza los beneficios del proyecto; sumarlo a ellos los duplica.')
C('¿Qué indicador de sostenibilidad complementa al ACB en una evaluación estratégica?',
  'Indicadores físicos como emisiones, uso de agua o pérdida de hábitat, junto con el resultado monetario',
  'Solo el PIB',
  'El número de empleados públicos',
  'La inflación',
  'Mantener indicadores físicos evita que todo se diluya en una cifra monetaria.')
N('Un programa de eficiencia energética cuesta 4 millones y ahorra energía por valor de 0,5 millones al año durante 12 años. Con una tasa del 4 %, ¿cuál es su VAN (en millones)?',
  '0,69', '2', '−0,69', '6',
  'VA del ahorro = 0,5 · [1 − 1,04⁻¹²]/0,04 = 4,69. VAN = 4,69 − 4 = 0,69.', 0.5 * (1 - 1.04 ** -12) / 0.04 - 4)
C('Si en el programa anterior el efecto rebote reduce el ahorro real un 20 %, ¿qué ocurre con el VAN?',
  'Pasa a ser negativo: el ahorro baja a 0,4 millones al año y su valor actual a 3,75',
  'No cambia',
  'Aumenta',
  'Se duplica',
  'VA = 0,4 · 9,385 ≈ 3,75 < 4. Ignorar el rebote puede convertir un proyecto malo en aparentemente bueno.')
C('¿Qué enfoque de evaluación considera explícitamente quién gana y quién pierde con una política?',
  'El análisis distributivo o de incidencia, complementario al ACB',
  'El VAN agregado',
  'La TIR',
  'El análisis del ciclo de vida',
  'Puede usar ponderaciones distributivas o presentar los efectos por grupos de renta o territorios.')
C('Un gobierno quiere saber si su zona de bajas emisiones redujo la contaminación. Las mediciones bajan, pero ese año hubo menos tráfico por obras en el centro. ¿Qué debe hacer la evaluación?',
  'Controlar el efecto de las obras, por ejemplo comparando con zonas similares y años anteriores',
  'Atribuir toda la reducción a la zona de bajas emisiones',
  'Descartar la evaluación',
  'Usar solo la valoración contingente',
  'Sin aislar los factores de confusión, el efecto estimado no es fiable.')
C('¿Qué aporta presentar un ACB con varios escenarios de tasa de descuento y de valores ambientales?',
  'Transparencia sobre cómo dependen las conclusiones de supuestos discutibles',
  'Un resultado único y seguro',
  'Elimina la necesidad de decidir',
  'Siempre aumenta el VAN',
  'Quien decide puede ver si la recomendación cambia con supuestos razonables.')
