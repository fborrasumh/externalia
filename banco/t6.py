from base import C, N
# Tema 6 · Valoración económica de los recursos naturales y ambientales (60)

C('Un humedal reduce las inundaciones en la ciudad vecina. ¿Qué tipo de valor es?',
  'Valor de uso indirecto', 'Valor de uso directo', 'Valor de existencia', 'Valor de legado',
  'Es un servicio ecológico de regulación del que se benefician personas que no visitan ni usan el humedal.')
C('Una persona paga una cuota a una asociación para conservar un bosque que quizá visite algún día. ¿Qué valor revela principalmente?',
  'Valor de opción', 'Valor de uso directo', 'Valor de uso indirecto', 'Valor de legado',
  'Paga por mantener la posibilidad de un uso futuro, no por un uso actual.')
C('Unos abuelos aportan dinero para proteger un paisaje para que lo disfruten sus nietos. ¿Qué valor es?',
  'Valor de legado', 'Valor de opción', 'Valor de uso directo', 'Valor de uso indirecto',
  'Es un valor de no uso orientado a las generaciones futuras.')
C('Al calcular el valor económico total de un manglar se suman el valor de la pesca que sostiene y el valor de la pesca comercial capturada en la zona. ¿Qué error se comete?',
  'Doble contabilización: el valor indirecto ya está en el valor de la pesca',
  'Se omite el valor de existencia',
  'Se usan precios de mercado',
  'No hay error',
  'El servicio de vivero del manglar se manifiesta precisamente en la pesca; sumarlo dos veces infla el total.')
C('¿Qué métodos pueden captar el valor de existencia del lince ibérico?',
  'Solo los de preferencias declaradas, como la valoración contingente o los experimentos de elección',
  'El coste de viaje', 'Los precios hedónicos', 'Los costes evitados',
  'Quien solo valora que exista no deja huella en ningún mercado: hay que preguntarle.')
C('¿Por qué la disposición a aceptar (DAA) suele ser mucho mayor que la disposición a pagar (DAP) en las encuestas?',
  'Por aversión a la pérdida y efecto dotación, sobre todo con bienes sin sustitutos cercanos',
  'Porque las personas mienten siempre en la DAA',
  'Porque la renta de los encuestados es menor',
  'Porque la DAP incluye impuestos',
  'La teoría predice diferencias pequeñas por el efecto renta; las observadas son mayores, lo que muestra sesgos conductuales.')
C('Una comunidad tiene derecho legal a un río limpio y una empresa quiere verter en él. ¿Qué medida de bienestar es la adecuada para valorar el daño?',
  'La disposición a aceptar una compensación por el deterioro',
  'La disposición a pagar por evitar el deterioro',
  'El coste de viaje al río',
  'El precio de mercado del agua',
  'Si el derecho es de la comunidad, el deterioro es una pérdida que habría que compensar: DAA.')
N('Un espacio natural recibe visitantes de tres zonas. La tasa de visitas por cada 1000 habitantes es V = 50 − 2C, donde C es el coste del viaje en €. La zona A está a C = 5 € y tiene 20.000 habitantes. ¿Cuántas visitas al año genera?',
  '800', '1000', '400', '40',
  'V = 50 − 10 = 40 visitas por 1000 habitantes; × 20 = 800 visitas.', 40 * 20)
N('Con V = 50 − 2C visitas por 1000 habitantes y C = 5 €, ¿cuál es el excedente del consumidor por cada 1000 habitantes de la zona A?',
  '400 €', '800 €', '200 €', '40 €',
  'Precio máximo (V = 0): C = 25. Excedente = ½ · 40 · (25 − 5) = 400 €.', 0.5 * 40 * 20)
N('Si la zona A del caso anterior tiene 20.000 habitantes y el excedente es de 400 € por cada 1000 habitantes, ¿cuál es su valor recreativo anual?',
  '8000 €', '400 €', '20.000 €', '16.000 €',
  '400 × 20 = 8000 €.', 400 * 20)
C('¿Qué valor mide el método del coste de viaje?',
  'El valor de uso recreativo del espacio para sus visitantes',
  'El valor económico total del espacio',
  'El valor de existencia',
  'El coste de restaurar el espacio',
  'Solo capta a quienes visitan; deja fuera el uso indirecto y los valores de no uso.')
C('En un estudio de coste de viaje, ¿qué problema plantea que muchos visitantes aprovechen el viaje para visitar varios lugares?',
  'Hay que repartir el coste del viaje entre destinos, o el valor del espacio se sobreestima',
  'Hace que el valor sea cero',
  'Impide calcular la demanda',
  'No plantea ningún problema',
  'Atribuir todo el coste de un viaje con varios destinos a uno solo infla su valor.')
C('¿Por qué es importante el valor del tiempo en el método del coste de viaje?',
  'Porque el tiempo de desplazamiento tiene un coste de oportunidad y omitirlo infravalora el espacio',
  'Porque el tiempo no tiene valor económico',
  'Porque solo cuenta el tiempo dentro del espacio',
  'Porque el tiempo de viaje es igual para todos',
  'Suele valorarse como una fracción del salario; su elección cambia mucho el resultado.')
N('Un modelo de precios hedónicos estima que cada decibelio adicional de ruido reduce el precio de una vivienda un 0,6 %. ¿Cuánto vale reducir 10 dB el ruido en una vivienda de 200.000 €?',
  '12.000 €', '1200 €', '6000 €', '120.000 €',
  '10 × 0,6 % = 6 % de 200.000 = 12.000 €.', 0.06 * 200000)
C('¿Qué supuesto requiere el método de precios hedónicos?',
  'Que los compradores conozcan las características ambientales y el mercado de la vivienda funcione bien',
  'Que todas las viviendas sean iguales',
  'Que los compradores no tengan en cuenta el entorno',
  'Que el precio de la vivienda sea fijado por el Estado',
  'Si los compradores no perciben la contaminación, su efecto no se refleja en el precio.')
C('Un estudio hedónico no encuentra efecto de la contaminación de un acuífero sobre el precio de las viviendas. ¿Qué explicación es posible?',
  'Que los compradores desconocían la contaminación',
  'Que la contaminación no causa ningún daño',
  'Que el método no sirve para la vivienda',
  'Que los precios de la vivienda son fijos',
  'El método solo capta lo que el mercado percibe; la ausencia de efecto no prueba la ausencia de daño.')
C('Los hogares de una ciudad compran agua embotellada por la mala calidad del agua del grifo. ¿Qué indica ese gasto?',
  'Un gasto defensivo, que suele ser un límite inferior del valor del daño',
  'El valor exacto del daño',
  'Un límite superior del valor del daño',
  'El valor de existencia del agua',
  'Quien compra agua aún sufre otros efectos (molestias, desconfianza); quien no compra puede valorar el daño sin poder pagar.')
C('¿Qué limitación tiene el método del coste de reposición para valorar un daño ambiental?',
  'Mide lo que cuesta restaurar, que puede ser mayor o menor que el valor del bien perdido',
  'Siempre sobrevalora el daño',
  'Solo sirve para bienes privados',
  'No se puede calcular',
  'Restaurar puede costar más de lo que se valora el bien (o la restauración puede ser imposible).')
C('¿Qué método usarías para valorar la pérdida de producción agrícola por la erosión del suelo?',
  'El de la función de producción (cambio en la productividad)',
  'La valoración contingente',
  'Los precios hedónicos',
  'El coste de viaje',
  'El daño se mide por la producción perdida o los insumos adicionales necesarios, a precios de mercado.')
C('En una encuesta de valoración contingente se pregunta: «¿Pagaría 20 € al año para restaurar la laguna?». ¿Qué formato es?',
  'Dicotómico (tipo referéndum)', 'Abierto', 'Tarjeta de pago', 'Subasta',
  'Se responde sí o no a una cifra; distintas submuestras reciben cifras distintas. Es el formato recomendado por el panel NOAA.')
C('¿Por qué el formato dicotómico tiende a reducir el sesgo estratégico?',
  'Porque se parece a votar un referéndum y es más difícil manipular el resultado con una sola respuesta',
  'Porque no pregunta por dinero',
  'Porque elimina el sesgo hipotético',
  'Porque la cifra es siempre cero',
  'En una pregunta abierta, exagerar o rebajar la cifra es fácil; en un sí o no, la respuesta sincera es la más sencilla.')
C('Una encuesta pregunta «¿pagaría usted 100 €?» y luego sube o baja la cifra. Las respuestas se concentran cerca de 100 €. ¿Qué sesgo puede haber?',
  'Sesgo del punto de partida (anclaje)', 'Sesgo estratégico', 'Sesgo del vehículo de pago', 'Insensibilidad al alcance',
  'La primera cifra sugiere un valor «razonable» y condiciona las respuestas.')
C('Los encuestados dan la misma DAP por salvar 2000 aves que por salvar 200.000. ¿Qué sesgo ilustra?',
  'Insensibilidad al alcance (embedding)', 'Sesgo del punto de partida', 'Sesgo de información', 'Respuesta protesta',
  'Indica que se valora una causa en general («salvar aves») más que el cambio concreto; cuestiona la validez del estudio.')
C('Una encuesta propone pagar mediante un nuevo impuesto y otra mediante una donación voluntaria. Las DAP difieren mucho. ¿Qué sesgo es?',
  'Sesgo del vehículo de pago', 'Sesgo estratégico', 'Sesgo hipotético', 'Sesgo de información',
  'La forma de pago influye por rechazo a los impuestos o por desconfianza en el uso de las donaciones.')
C('¿Qué es el sesgo hipotético en valoración contingente?',
  'Las personas declaran pagar más de lo que pagarían si el pago fuera real',
  'Las personas no entienden el escenario',
  'Las personas mienten para que paguen otros',
  'La cifra inicial condiciona la respuesta',
  'Al no haber pago real, la DAP declarada tiende a ser mayor que la real.')
N('En una encuesta, 100 personas dan su DAP: 30 dicen 0 € porque no les interesa, 50 dicen 20 €, 10 dicen 50 € y 10 dicen 0 € «porque deben pagar las empresas». ¿Cuál es la DAP media, tratando aparte las protestas?',
  '16,67 €', '15,00 €', '25,00 €', '20,00 €',
  'Se excluyen las 10 protestas: (30 · 0 + 50 · 20 + 10 · 50)/90 = 1500/90 ≈ 16,67 €.', 1500 / 90)
N('En el caso anterior, ¿qué DAP media se obtendría si se contaran las protestas como ceros?',
  '15 €', '16,67 €', '25 €', '18,75 €',
  '1500/100 = 15 €. Contarlas como ceros sesga a la baja.', 15)
N('En el caso anterior, ¿cuál es la DAP mediana entre las 90 respuestas válidas?',
  '20 €', '0 €', '16,67 €', '50 €',
  'Ordenadas: 30 ceros, 50 de 20 € y 10 de 50 €. Las posiciones 45 y 46 son 20 €.', 20)
C('¿Por qué a veces se usa la mediana de la DAP en lugar de la media para tomar decisiones públicas?',
  'Porque es menos sensible a respuestas extremas y refleja lo que aceptaría la mitad de la población',
  'Porque siempre es mayor que la media',
  'Porque es más fácil de calcular',
  'Porque incluye las respuestas protesta',
  'La media puede estar dominada por unos pocos valores muy altos; la mediana se relaciona con la votación por mayoría.')
N('La DAP media por hogar para proteger un parque es de 12 € al año. La región tiene 400.000 hogares, pero solo el 60 % conoce el parque y se considera población relevante. ¿Cuál es el valor agregado?',
  '2.880.000 €', '4.800.000 €', '1.920.000 €', '12.000.000 €',
  '12 × 400.000 × 0,6 = 2.880.000 €. La elección de la población relevante cambia mucho el resultado.', 12 * 400000 * 0.6)
C('¿Qué ventaja tienen los experimentos de elección sobre la valoración contingente?',
  'Permiten estimar el valor de cada atributo del bien por separado',
  'No tienen sesgo hipotético',
  'Solo miden valores de uso',
  'No necesitan encuestas',
  'Al combinar atributos (superficie, especies, acceso, precio) se obtienen valores marginales de cada uno.')
N('En un experimento de elección, el coeficiente de «aumento de 1 km de río restaurado» es 0,3 y el del precio es −0,02 (por €). ¿Cuál es la disposición a pagar marginal por 1 km?',
  '15 €', '0,006 €', '6 €', '0,3 €',
  'DAP marginal = −(coeficiente del atributo / coeficiente del precio) = 0,3/0,02 = 15 €.', 0.3 / 0.02)
C('¿Qué es la transferencia de beneficios?',
  'Usar valores estimados en otros estudios para valorar un bien similar en otro lugar',
  'Transferir dinero de quien contamina a quien sufre el daño',
  'Ceder los derechos de propiedad de un recurso',
  'Compensar a los perdedores de un proyecto',
  'Es barata y rápida, pero los errores pueden ser grandes si los lugares o poblaciones difieren.')
N('Un estudio en otra región estimó una DAP de 30 € por hogar para un humedal, con renta media de 25.000 €. La región de destino tiene renta de 20.000 € y se supone una elasticidad renta de la DAP igual a 1. ¿Qué DAP se transfiere?',
  '24 €', '30 €', '37,5 €', '20 €',
  'DAP ajustada = 30 · (20.000/25.000)¹ = 24 €.', 30 * 20000 / 25000)
C('¿Qué afirmación sobre valorar monetariamente la naturaleza es correcta?',
  'Expresa preferencias humanas en una unidad común para poder compararlas; no implica vender el bien',
  'Supone que todo puede comprarse y venderse',
  'Siempre sobrevalora los bienes ambientales',
  'Solo es válida para bienes con precio de mercado',
  'Valorar sirve para que los efectos ambientales no cuenten como cero en las decisiones.')
C('¿Qué crítica ética recibe la valoración monetaria?',
  'Que hay valores (derechos, sagrado, intrínseco) que no se pueden intercambiar por dinero',
  'Que es demasiado barata',
  'Que solo la usan los ecologistas',
  'Que no usa encuestas',
  'Las respuestas protesta y lexicográficas reflejan que algunas personas rechazan compensar ciertos daños.')
C('¿Qué es una preferencia lexicográfica en valoración ambiental?',
  'Una persona que no acepta ningún pago por perder un bien: no hay compensación posible',
  'Preferir los bienes por orden alfabético',
  'Una DAP muy baja',
  'Una respuesta estratégica',
  'Implica que no hay intercambio posible entre el bien y el dinero.')
C('El panel NOAA (1993) aceptó la valoración contingente para juicios por daños si se cumplían ciertas condiciones. ¿Cuál es una de ellas?',
  'Usar el formato referéndum y comprobar la sensibilidad al alcance',
  'Preguntar siempre la DAA',
  'Usar solo encuestas telefónicas',
  'No informar a los encuestados del bien',
  'Surgió tras el vertido del Exxon Valdez; recomendó formatos conservadores y pruebas de validez.')
C('¿Qué se entiende por validez de contenido en una encuesta de valoración?',
  'Que el escenario, el bien y el vehículo de pago estén bien descritos y sean creíbles',
  'Que las cifras coincidan con precios de mercado',
  'Que la muestra sea muy grande',
  'Que la DAP sea alta',
  'Un escenario confuso o increíble produce respuestas poco fiables.')
C('¿Qué es la validez de constructo?',
  'Que la DAP se relacione como predice la teoría con renta, uso o actitudes',
  'Que la encuesta tenga muchas preguntas',
  'Que la DAP sea cero',
  'Que el bien sea un bien público',
  'Si la DAP no aumenta con la renta o con el uso del bien, los resultados son sospechosos.')
C('¿Qué método es más adecuado para valorar la mejora de calidad del aire en una ciudad para sus residentes?',
  'Precios hedónicos o valoración contingente',
  'Coste de viaje',
  'Coste de reposición',
  'Función de producción agrícola',
  'Los residentes no viajan para disfrutarla; se refleja en la vivienda o se puede preguntar.')
C('¿Por qué los métodos de preferencias reveladas se consideran más fiables por muchos economistas?',
  'Porque se basan en decisiones reales con dinero real, no en respuestas hipotéticas',
  'Porque captan los valores de no uso',
  'Porque no requieren datos',
  'Porque siempre dan valores más altos',
  'A cambio, solo pueden valorar lo que deja huella en algún mercado.')
N('Una contaminación de un río obliga a un municipio a gastar 300.000 € al año más en potabilizar el agua. Además, los pescadores pierden capturas por 120.000 € al año. ¿Cuál es, como mínimo, el valor anual del daño?',
  '420.000 €', '300.000 €', '120.000 €', '180.000 €',
  'Gastos defensivos + pérdidas de producción: 420.000 €. Faltan otros daños (recreo, ecosistemas), por eso es un mínimo.', 300000 + 120000)
C('¿Qué ocurre con el valor de un espacio natural en el método del coste de viaje si aparece un espacio sustituto cerca?',
  'Disminuye, porque la demanda de visitas al primero se reduce y se vuelve más elástica',
  'Aumenta',
  'No cambia',
  'Se duplica',
  'Omitir sustitutos en el modelo sobrevalora el espacio estudiado.')
C('¿Qué indica la diferencia entre el excedente compensatorio y el equivalente?',
  'Dependen de si la persona tiene derecho a la situación inicial o a la nueva, y llevan a DAP o DAA',
  'Uno mide valores de uso y otro de no uso',
  'Son métodos de preferencias reveladas',
  'Son siempre idénticos',
  'Compensatorio: mantiene el bienestar inicial; equivalente: alcanza el bienestar final sin el cambio.')
C('¿Para qué se usa la valoración económica en la responsabilidad ambiental?',
  'Para cuantificar el daño que el responsable debe reparar o compensar',
  'Para fijar el precio de venta de un espacio protegido',
  'Para decidir los impuestos de los ciudadanos',
  'Para calcular el PIB',
  'La normativa de responsabilidad prioriza la reparación; la valoración ayuda a dimensionar la compensación.')
C('¿Qué ventaja tiene valorar los servicios ecosistémicos en lugar del ecosistema completo?',
  'Permite medir cambios marginales concretos, que son los que se deciden en la práctica',
  'Siempre da un valor mayor',
  'Elimina la necesidad de datos ecológicos',
  'Evita los juicios de valor',
  'Las decisiones suelen afectar a una parte del ecosistema, no a su existencia completa.')
C('¿Qué crítica recibe el célebre estudio que estimó el valor de los servicios ecosistémicos del planeta (Costanza y otros, 1997)?',
  'Que valorar el total no tiene sentido económico: sin ellos no habría economía ni vida',
  'Que el valor estimado era cero',
  'Que solo valoró bienes con precio',
  'Que no usó ninguna fuente',
  'La valoración económica tiene sentido para cambios marginales; el total es una cifra de sensibilización.')
C('¿Qué ocurre con la DAP declarada si la encuesta da información detallada sobre los beneficios del proyecto?',
  'Puede aumentar o cambiar: el resultado depende de la información dada (sesgo de información)',
  'No cambia nunca',
  'Se hace siempre cero',
  'Se reduce siempre',
  'La información debe ser equilibrada y realista; si no, la encuesta mide la persuasión, no la preferencia.')
C('Un estudio de valoración contingente obtiene 35 % de respuestas protesta. ¿Qué conviene hacer?',
  'Revisar el diseño del escenario y el vehículo de pago, porque muchas personas rechazan el planteamiento',
  'Contarlas como ceros y continuar',
  'Eliminar la encuesta entera',
  'Multiplicar la DAP media por 1,35',
  'Un porcentaje tan alto indica un problema de diseño o de credibilidad que puede sesgar la muestra válida.')
N('Una vivienda cerca de un parque cuesta 240.000 € y otra idéntica lejos del parque, 220.000 €. Si la diferencia se debe solo al parque y el tipo de interés es del 4 %, ¿qué valor anual implícito tiene la cercanía al parque?',
  '800 €', '20.000 €', '8000 €', '400 €',
  'La diferencia de precio (20.000 €) es el valor actual de una renta perpetua: 20.000 · 0,04 = 800 € al año.', 20000 * 0.04)
C('¿Qué ventaja tiene la valoración contingente frente a los métodos indirectos?',
  'Puede valorar cambios que aún no han ocurrido y valores de no uso',
  'Está libre de sesgos',
  'No requiere encuestas',
  'Usa siempre precios de mercado',
  'Es el método más flexible, a cambio de ser el más expuesto a sesgos.')
C('¿Qué es un precio sombra?',
  'El valor social de un bien o recurso cuando el precio de mercado no existe o está distorsionado',
  'El precio en el mercado negro',
  'El precio fijado por el Estado',
  'El precio de los bienes de lujo',
  'Se usa en evaluación de proyectos para reflejar el coste de oportunidad real.')
N('Un estudio de coste de viaje estima la demanda individual de visitas V = 12 − 0,4C, con C en €. Para un visitante con C = 10 €, ¿cuál es su excedente anual?',
  '80 €', '40 €', '8 €', '160 €',
  'V = 8 visitas. Precio máximo: 12/0,4 = 30 €. Excedente: ½ · 8 · (30 − 10) = 80 €.', 0.5 * 8 * 20)
C('Si en el estudio anterior el parque empezara a cobrar 5 € por visita, ¿qué ocurriría con el excedente de ese visitante?',
  'Disminuiría, porque el coste total pasa a 15 € y hace menos visitas',
  'No cambiaría, porque el coste de viaje es el mismo',
  'Aumentaría, porque el parque obtiene ingresos',
  'Se haría cero',
  'Con C = 15: V = 6 y el excedente pasa a ½ · 6 · 15 = 45 €. Parte se convierte en ingreso del parque y parte se pierde.')
C('¿Cuál de estos sesgos tiende a producir una DAP mayor que la real?',
  'El sesgo hipotético', 'Las respuestas protesta contadas como ceros', 'El vehículo de pago impuesto', 'El sesgo del polizón en una contribución voluntaria',
  'En un escenario sin pago real se tiende a exagerar; las demás opciones suelen rebajar la DAP.')
C('Para un parque visitado por turistas extranjeros, ¿qué población debe incluirse en un análisis coste-beneficio español?',
  'Depende del ámbito del análisis: si es nacional, se suele contar solo a los residentes',
  'Siempre a todos los visitantes, sea cual sea el ámbito',
  'Solo a los habitantes del municipio',
  'A nadie, porque los turistas no pagan impuestos',
  'La «posición» del análisis (quién cuenta) es una decisión previa que cambia el resultado.')
C('Un daño ambiental se valora en 5 millones mediante un estudio de DAP y en 9 millones mediante uno de DAA. ¿Qué cifra es más adecuada?',
  'Depende de quién tiene el derecho: si los afectados tienen derecho al bien intacto, la de DAA',
  'Siempre la menor, por prudencia',
  'Siempre la mayor',
  'La media de ambas',
  'La elección entre DAP y DAA no es técnica: depende de la asignación de derechos.')
