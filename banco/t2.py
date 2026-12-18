from base import C, N
# Tema 2 · El mercado (I): oferta y demanda (60)

C('Sube el precio de los coches eléctricos y, a la vez, aumenta la demanda de coches eléctricos. ¿Qué explicación es coherente con la ley de la demanda?',
  'Ha aumentado algo distinto del precio (renta, ayudas, precio de la gasolina) y la curva se ha desplazado',
  'Los coches eléctricos son una excepción a la ley de la demanda',
  'La subida del precio ha provocado la subida de la demanda',
  'La demanda de coches eléctricos es perfectamente inelástica',
  'La ley de la demanda se refiere a cambios del precio propio con lo demás constante. Que suban juntos indica un desplazamiento de la demanda.')
C('Sube el precio del gasóleo. ¿Qué ocurre en el mercado de autobuses urbanos, si son sustitutivos del coche?',
  'Aumenta la demanda de autobús: la curva se desplaza a la derecha',
  'Aumenta la cantidad demandada de autobús por un movimiento a lo largo de la curva',
  'Disminuye la demanda de autobús, porque el gasóleo es un factor de producción',
  'No cambia nada, porque el precio del billete no varía',
  'El gasóleo encarece la alternativa (el coche): a cada precio del billete se demandan más viajes en autobús.')
C('La renta de los hogares aumenta y cae el consumo de leña para calefacción. ¿Qué tipo de bien es la leña para esos hogares?',
  'Un bien inferior', 'Un bien de lujo', 'Un bien complementario', 'Un bien normal con demanda inelástica',
  'Si la demanda baja al subir la renta, la elasticidad renta es negativa: bien inferior.')
C('Una sequía reduce la cosecha de aceituna y, al mismo tiempo, una campaña sobre la dieta mediterránea aumenta el interés por el aceite. ¿Qué se puede asegurar del mercado del aceite?',
  'El precio sube; la cantidad puede subir, bajar o quedar igual',
  'La cantidad sube; el precio es incierto',
  'El precio y la cantidad suben',
  'El precio baja y la cantidad sube',
  'Menos oferta y más demanda empujan el precio al alza; sobre la cantidad, los efectos son opuestos.')
C('Se abarata la tecnología de las placas solares y, a la vez, baja el precio de la electricidad de red (un sustitutivo del autoconsumo). ¿Qué ocurre en el mercado de placas?',
  'El precio baja; la cantidad es incierta',
  'La cantidad sube; el precio es incierto',
  'El precio y la cantidad bajan',
  'El precio sube y la cantidad baja',
  'Más oferta y menos demanda empujan el precio a la baja; sobre la cantidad, los efectos se contraponen.')
N('La demanda de un servicio de recogida selectiva es Qd = 200 − 4P y la oferta es Qs = 20 + 2P. ¿Cuál es la cantidad de equilibrio?',
  '80', '30', '120', '60',
  'P* = (200 − 20)/(4 + 2) = 30; Q* = 200 − 4 · 30 = 80.', 200 - 4 * 30)
N('Demanda Qd = 120 − 3P y oferta Qs = 2P − 10. Si el gobierno fija un precio máximo de 20, ¿qué exceso de demanda aparece?',
  '30 unidades', '60 unidades', '26 unidades', '0 unidades',
  'A P = 20: Qd = 60 y Qs = 30. Escasez de 30. El equilibrio sería P = 26, por encima del máximo.', (120 - 60) - (40 - 10))
N('Demanda Qd = 120 − 3P y oferta Qs = 2P − 10. Si se fija un precio mínimo de 30, ¿qué exceso de oferta aparece?',
  '20 unidades', '50 unidades', '30 unidades', '10 unidades',
  'A P = 30: Qd = 30 y Qs = 50. El equilibrio está en P = 26.', 50 - 30)
N('La demanda de agua de una ciudad es Q = 500 − 50P. ¿Cuál es la elasticidad-precio (en valor absoluto) cuando P = 4?',
  '0,67', '1,50', '50,00', '0,40',
  'Q = 300; |E| = 50 · 4 / 300 ≈ 0,67. Demanda inelástica en ese punto.', 50 * 4 / 300)
N('Con la demanda Q = 500 − 50P, ¿a qué precio es máximo el gasto total de los consumidores?',
  'P = 5', 'P = 10', 'P = 2,5', 'P = 0',
  'El gasto es máximo donde |E| = 1, en el punto medio de la recta: P = 10/2 = 5.', 5)
C('Un ayuntamiento sube un 10 % la tarifa del agua y la recaudación aumenta. ¿Qué se puede deducir?',
  'Que la demanda de agua era inelástica en ese tramo de precios',
  'Que la demanda de agua era elástica en ese tramo de precios',
  'Que la cantidad consumida aumentó',
  'Que la elasticidad era exactamente 1',
  'Si el gasto (precio × cantidad) sube con el precio, la cantidad cayó menos que el 10 %: |E| < 1.')
N('Cuando el precio de la gasolina pasa de 1,50 a 1,80 €/l, el consumo pasa de 1000 a 940 litros. ¿Cuál es la elasticidad-precio por el método del punto medio, en valor absoluto?',
  '0,34', '0,06', '0,30', '2,9',
  'ΔQ/Q medio = 60/970 ≈ 0,0619; ΔP/P medio = 0,30/1,65 ≈ 0,1818; |E| ≈ 0,34.', (60 / 970) / (0.30 / 1.65))
C('¿Por qué la demanda de combustible es más elástica a largo plazo que a corto?',
  'Con tiempo, los consumidores cambian de vehículo, de vivienda o de hábitos',
  'Porque a largo plazo bajan los precios',
  'Porque a largo plazo la renta crece',
  'Porque a corto plazo hay más sustitutivos',
  'La capacidad de adaptarse aumenta con el plazo: los sustitutivos (coche eficiente, transporte público) requieren tiempo.')
C('La elasticidad cruzada entre la demanda de baterías domésticas y el precio de las placas solares es −0,8. ¿Qué significa?',
  'Son complementarios: si suben las placas, baja la demanda de baterías',
  'Son sustitutivos: si suben las placas, sube la demanda de baterías',
  'Son independientes',
  'Las baterías son un bien inferior',
  'Una elasticidad cruzada negativa indica complementariedad: se usan juntos.')
C('La elasticidad renta de los viajes en avión es 1,6. Si la renta crece un 5 %, ¿qué cabe esperar?',
  'Los viajes aumentan alrededor de un 8 %, más que la renta',
  'Los viajes aumentan alrededor de un 1,6 %',
  'Los viajes disminuyen alrededor de un 8 %',
  'Los viajes aumentan alrededor de un 3,1 %',
  '1,6 × 5 % = 8 %. Es un bien de lujo (elasticidad renta mayor que 1), con implicaciones para las emisiones si crece la renta.')
N('La demanda de un producto es Qd = 100 − 2P y la oferta Qs = 3P. Se establece un impuesto de 10 € por unidad que pagan legalmente los vendedores. ¿Cuánto sube el precio que pagan los consumidores?',
  '6 €', '10 €', '4 €', '0 €',
  'Sin impuesto P = 20. Con impuesto: 100 − 2P = 3(P − 10) → P = 26. El consumidor soporta 6 € de los 10 (d/(b + d) = 3/5).', 26 - 20)
N('Con Qd = 100 − 2P, Qs = 3P y un impuesto de 10 € por unidad, ¿cuánto recauda el Estado?',
  '480 €', '600 €', '400 €', '520 €',
  'Con impuesto P = 26 y Q = 100 − 52 = 48. Recaudación = 10 × 48.', 10 * 48)
N('Con Qd = 100 − 2P, Qs = 3P y un impuesto de 10 € por unidad (sin externalidades), ¿cuál es la pérdida de eficiencia?',
  '60 €', '120 €', '480 €', '30 €',
  'La cantidad baja de 60 a 48: ½ · 10 · 12 = 60 €.', 0.5 * 10 * (60 - 48))
C('Un impuesto se cobra legalmente a los productores. ¿Quién soporta la mayor parte de la carga?',
  'El lado del mercado con la curva más inelástica',
  'Siempre los productores, que son quienes lo ingresan',
  'Siempre los consumidores, porque se traslada al precio',
  'Se reparte siempre a partes iguales',
  'La incidencia económica la deciden las elasticidades: quien menos puede ajustar su cantidad soporta más.')
C('¿Qué ocurre si el mismo impuesto unitario se cobra a los compradores en vez de a los vendedores?',
  'El reparto económico de la carga y la cantidad final son los mismos',
  'Lo pagan íntegramente los compradores',
  'La cantidad intercambiada es mayor',
  'La recaudación es menor',
  'Solo cambia qué curva se desplaza; el precio neto que recibe el vendedor y el bruto que paga el comprador son los mismos.')
N('Demanda P = 60 − Q y oferta P = 10 + Q. ¿Cuál es el excedente del consumidor en el equilibrio?',
  '312,5', '625', '156,25', '450',
  'Q* = 25 y P* = 35. EC = ½ · 25 · (60 − 35) = 312,5.', 0.5 * 25 * 25)
N('Demanda P = 60 − Q y oferta P = 10 + Q. ¿Cuál es la suma de los excedentes del consumidor y del productor?',
  '625', '312,5', '875', '1250',
  'EC = 312,5 y EP = ½ · 25 · (35 − 10) = 312,5. Total 625.', 625)
C('¿Qué ocurre con el excedente total cuando se fija un precio máximo por debajo del equilibrio en un mercado sin fallos?',
  'Disminuye, porque se intercambian menos unidades que en el equilibrio',
  'Aumenta, porque los consumidores pagan menos',
  'No cambia, solo se redistribuye',
  'Aumenta el del productor y disminuye el del consumidor',
  'Se vende solo lo que se ofrece al precio máximo; las unidades que no se intercambian generan una pérdida de eficiencia.')
C('Un precio máximo para el alquiler puede aumentar el excedente de los consumidores que consiguen vivienda. ¿Qué otro efecto produce?',
  'Excluye a quienes no encuentran vivienda y reduce la oferta a largo plazo',
  'Aumenta la oferta de vivienda a largo plazo',
  'Elimina la escasez de vivienda',
  'No tiene efectos sobre la cantidad',
  'Con el precio por debajo del equilibrio la cantidad ofrecida cae, sobre todo a largo plazo, cuando la oferta es más elástica.')
C('¿Qué representa el área bajo la curva de demanda entre 0 y la cantidad comprada?',
  'El beneficio total de los consumidores, medido por su disposición a pagar',
  'El gasto total de los consumidores',
  'El excedente del productor',
  'El coste total de producción',
  'La demanda refleja la disposición marginal a pagar; su área es el valor total. Restando el gasto se obtiene el excedente.')
C('Una helada destruye parte de la cosecha de naranja, cuya demanda es inelástica. ¿Qué ocurre con los ingresos totales de los agricultores en conjunto?',
  'Aumentan, porque el precio sube proporcionalmente más de lo que cae la cantidad',
  'Disminuyen, porque venden menos',
  'No cambian',
  'Disminuyen, porque baja el precio',
  'Con demanda inelástica, una reducción de la oferta eleva el gasto total. Los agricultores sin cosecha, en cambio, pierden.')
C('¿Qué ocurre si una demanda lineal se hace más plana (más elástica) y la oferta no cambia, ante un impuesto?',
  'Los consumidores soportan una parte menor del impuesto y la cantidad cae más',
  'Los consumidores soportan una parte mayor del impuesto',
  'La recaudación aumenta siempre',
  'La pérdida de eficiencia disminuye',
  'Con una demanda más elástica, los compradores abandonan el mercado con facilidad y la carga recae en los vendedores.')
C('¿Qué afirmación sobre una demanda lineal es correcta?',
  'Su pendiente es constante, pero su elasticidad cambia a lo largo de la curva',
  'Su elasticidad es constante e igual a la pendiente',
  'Es elástica en todos sus puntos',
  'Es inelástica cuando el precio es alto',
  'La elasticidad depende de P/Q: es alta en la parte superior y baja en la inferior.')
C('Una demanda es perfectamente inelástica. Si se aplica un impuesto unitario:',
  'Los consumidores pagan todo el impuesto y la cantidad no cambia',
  'Los productores pagan todo el impuesto',
  'La cantidad cae a cero',
  'La pérdida de eficiencia es máxima',
  'Si la cantidad demandada no responde al precio, el precio sube en todo el impuesto y no hay pérdida de eficiencia.')
C('La oferta de suelo en un centro histórico es casi perfectamente inelástica. ¿Quién soporta un impuesto sobre su uso?',
  'Casi por completo los propietarios del suelo',
  'Casi por completo los usuarios',
  'Se reparte a partes iguales',
  'Nadie, porque el impuesto no cambia la cantidad',
  'Con oferta inelástica el precio neto del vendedor cae en casi todo el impuesto; es la base del impuesto sobre el suelo.')
C('Se espera que el precio de los derechos de emisión suba el año próximo. ¿Qué ocurre hoy en el mercado de derechos?',
  'Aumenta la demanda actual de derechos (y baja la oferta), y sube el precio hoy',
  'Baja la demanda actual de derechos',
  'No ocurre nada hasta que el precio suba',
  'Aumenta la oferta actual de derechos y baja el precio',
  'Las expectativas desplazan las curvas: comprar ahora para usar o revender más tarde eleva la demanda presente.')
C('Un mercado está en equilibrio y entra una subvención a los compradores de bombas de calor. ¿Qué efecto tiene en el mercado?',
  'Desplaza la demanda a la derecha; suben el precio que reciben los vendedores y la cantidad',
  'Desplaza la oferta a la derecha y baja el precio',
  'Sube el precio para los compradores',
  'No cambia la cantidad, solo el precio',
  'Parte de la subvención acaba en los vendedores a través de un precio más alto, según las elasticidades.')
N('Demanda Qd = 90 − 2P, oferta Qs = 3P. Una subvención de 5 € por unidad a los compradores. ¿Cuál es la nueva cantidad intercambiada?',
  '60', '54', '66', '50',
  'La demanda en términos del precio del vendedor pasa a 90 − 2(P − 5) = 100 − 2P. Con 3P: P = 20, Q = 60. Sin subvención, Q = 54.', 60)
C('¿Qué ocurre con el precio de equilibrio si aumenta la oferta y la demanda es perfectamente elástica?',
  'No cambia; aumenta toda la cantidad',
  'Baja, y la cantidad no cambia',
  'Baja, y la cantidad aumenta',
  'Sube, y la cantidad baja',
  'Con demanda horizontal el precio está fijado; los cambios de oferta solo alteran la cantidad.')
C('La demanda de agua para riego es muy inelástica en el corto plazo. ¿Qué implica para una política de precios del agua?',
  'Subir el precio reduce poco el consumo a corto plazo y aumenta mucho lo que pagan los regantes',
  'Subir el precio reduce mucho el consumo a corto plazo',
  'Subir el precio reduce la recaudación',
  'El precio no influye en el consumo a ningún plazo',
  'Con demanda inelástica el precio recauda más de lo que ahorra a corto plazo; a largo plazo el ahorro puede ser mayor (riego eficiente, cultivos).')
C('Un economista quiere saber si los coches eléctricos y el transporte público son sustitutivos. ¿Qué debe medir?',
  'La elasticidad cruzada entre la demanda de uno y el precio del otro',
  'La elasticidad renta de ambos',
  'La elasticidad-precio de cada uno',
  'La pendiente de la oferta de cada uno',
  'La elasticidad cruzada positiva indica sustitución; negativa, complementariedad.')
C('Se espera que la población de una comarca aumente mucho por el teletrabajo. ¿Qué efecto tendrá en el mercado de la vivienda, con oferta inelástica a corto plazo?',
  'Subidas de precio grandes y aumentos de cantidad pequeños a corto plazo',
  'Aumentos de cantidad grandes y precios estables',
  'Bajadas de precio',
  'Ningún efecto hasta que se construyan viviendas',
  'Con oferta inelástica, un aumento de la demanda se traduce sobre todo en precio.')
N('Demanda Q = 80 − 2P y oferta Q = 2P. Una nueva norma ambiental eleva los costes y la oferta pasa a Q = 2P − 20. ¿Cuánto sube el precio de equilibrio?',
  '5', '10', '20', '2,5',
  'Antes: 80 − 2P = 2P → P = 20. Después: 80 − 2P = 2P − 20 → P = 25.', 25 - 20)
N('En el caso anterior (Q = 80 − 2P; la oferta pasa de Q = 2P a Q = 2P − 20), ¿cuánto cae el excedente del consumidor?',
  '175', '100', '400', '225',
  'Antes Q = 40 y P = 20; EC = ½ · 40 · (40 − 20) = 400. Después Q = 30 y P = 25; EC = ½ · 30 · 15 = 225. Cae 175.', 400 - 225)
C('¿Qué afirmación sobre el equilibrio competitivo es INCORRECTA?',
  'Garantiza un reparto justo de la renta',
  'Maximiza la suma de excedentes si no hay fallos de mercado',
  'Iguala la disposición a pagar marginal y el coste marginal',
  'Se alcanza cuando la cantidad ofrecida iguala a la demandada',
  'La eficiencia no dice nada sobre la equidad: un equilibrio eficiente puede ser muy desigual.')
C('¿Qué ocurre con la oferta de un producto agrícola si sube el precio de los fertilizantes?',
  'Se desplaza a la izquierda: a cada precio se ofrece menos',
  'Se desplaza a la derecha',
  'No se desplaza; disminuye la cantidad ofrecida a lo largo de la curva',
  'Se hace perfectamente inelástica',
  'Los costes de los factores desplazan la oferta; el precio del propio producto la recorre.')
C('Un gobierno subvenciona la compra de leña con 2 € por saco. Los productores reciben 1,5 € más por saco y los compradores pagan 0,5 € menos. ¿Qué se puede deducir?',
  'La oferta es más inelástica que la demanda',
  'La demanda es más inelástica que la oferta',
  'La oferta es perfectamente elástica',
  'La subvención se pierde por completo',
  'Como con los impuestos, el lado más inelástico se queda la mayor parte del beneficio de la subvención.')
N('La demanda de entradas a un parque es Q = 1000 − 40P (miles al año). Si la entrada pasa de 5 a 10 €, ¿cuánto cambia la recaudación, en miles de euros?',
  '+2000', '−2000', '+4000', '+1000',
  'A 5 €: Q = 800 y se recaudan 4000. A 10 €: Q = 600 y se recaudan 6000. La demanda es inelástica en ese tramo (el gasto máximo está en P = 12,5).', 6000 - 4000)
C('¿Cuál es el efecto de un aumento de la población turística sobre el mercado del agua de una isla, con oferta fija a corto plazo?',
  'Si el precio no puede subir, aparecen restricciones y cortes; si puede, sube el precio',
  'Aumenta la cantidad consumida sin cambiar el precio',
  'Baja el precio del agua',
  'No afecta, porque el agua es un bien público',
  'Con oferta fija, más demanda solo puede resolverse con precio o racionamiento.')
C('¿Cuál de estos cambios produce un movimiento a lo largo de la curva de oferta de energía eólica?',
  'Una subida del precio de la electricidad en el mercado mayorista',
  'Una mejora en el diseño de las turbinas',
  'Una subvención por MWh producido',
  'Un aumento del coste de los terrenos',
  'Solo el precio del propio bien mueve a lo largo de la curva; tecnología, subvenciones y costes la desplazan.')
C('Un mercado tiene demanda Qd = 100 − P y oferta Qs = P. El gobierno fija un precio mínimo de 40. ¿Qué ocurre?',
  'Nada: el precio mínimo está por debajo del equilibrio (50) y no es efectivo',
  'Aparece un exceso de oferta de 20',
  'Aparece un exceso de demanda de 20',
  'El precio baja a 40',
  'Un precio mínimo solo es efectivo si está por encima del de equilibrio.')
C('¿Por qué la elasticidad de la oferta suele ser mayor a largo plazo?',
  'Porque las empresas pueden ampliar capacidad y entrar nuevas empresas',
  'Porque los consumidores se adaptan',
  'Porque bajan los costes fijos',
  'Porque disminuye la demanda',
  'A corto plazo hay factores fijos; a largo plazo todo se puede ajustar.')
N('La demanda es Qd = 150 − 5P y la oferta Qs = 10P. Si se cobra un impuesto de 6 € por unidad a los compradores, ¿qué precio neto reciben los vendedores?',
  '8', '10', '14', '6',
  'Sin impuesto P = 10. Los compradores pagan Pv + 6: 150 − 5(Pv + 6) = 10Pv → Pv = 8. Los compradores pagan 14.', 120 / 15)
N('Con Qd = 150 − 5P, Qs = 10P y un impuesto de 6 €, ¿qué parte del impuesto soportan los compradores?',
  '4 €', '2 €', '6 €', '3 €',
  'Pagan 14 frente a 10 antes: 4 €. Coincide con d/(b + d) · t = 10/15 · 6.', 14 - 10)
C('¿Qué diferencia hay entre «oferta» y «cantidad ofrecida»?',
  'La oferta es la relación entre precio y cantidad; la cantidad ofrecida es un punto de esa relación',
  'Son sinónimos',
  'La oferta se refiere a una empresa y la cantidad ofrecida al mercado',
  'La cantidad ofrecida es siempre mayor que la oferta',
  'Confundirlas lleva a errores: un cambio de precio cambia la cantidad ofrecida, no la oferta.')
C('Si la demanda de un producto contaminante es muy elástica, un impuesto sobre él:',
  'Reduce mucho la cantidad consumida y recauda relativamente poco',
  'Reduce poco la cantidad y recauda mucho',
  'No modifica la cantidad',
  'Lo pagan íntegramente los productores y la cantidad no cambia',
  'Con demanda elástica los consumidores abandonan el producto: buen efecto ambiental, base imponible pequeña.')
C('¿Qué indica que un mercado tenga exceso de demanda persistente?',
  'Que algo impide que el precio suba hasta el equilibrio',
  'Que el precio está por encima del equilibrio',
  'Que la oferta es perfectamente elástica',
  'Que el mercado está en equilibrio',
  'En un mercado libre, el exceso de demanda presiona el precio al alza; si persiste, hay un precio regulado o rigideces.')
N('Si la elasticidad-precio de la demanda de electricidad es −0,2, ¿cuánto debe subir el precio para reducir el consumo un 5 %?',
  '25 %', '1 %', '5 %', '10 %',
  '%ΔP = %ΔQ / E = −5 % / −0,2 = 25 %. Las demandas inelásticas requieren grandes cambios de precio.', 5 / 0.2)
C('La elasticidad-precio de la demanda de tabaco es −0,4 y la de un refresco de marca, −2,5. ¿Qué explica la diferencia?',
  'El refresco tiene muchos sustitutivos cercanos; el tabaco, pocos y genera dependencia',
  'El tabaco es un bien de lujo',
  'El refresco es un bien inferior',
  'El tabaco tiene mayor peso en el presupuesto',
  'Los sustitutivos y la necesidad (o adicción) son los principales determinantes de la elasticidad.')
C('Dos impuestos recaudan lo mismo: uno sobre un bien de demanda inelástica y otro sobre uno de demanda elástica. ¿Cuál genera menor pérdida de eficiencia?',
  'El que grava el bien de demanda inelástica',
  'El que grava el bien de demanda elástica',
  'Ambos generan la misma pérdida',
  'Ninguno genera pérdida de eficiencia',
  'La pérdida de eficiencia crece con la reducción de la cantidad; con demanda inelástica la cantidad apenas cambia.')
C('¿Por qué no basta con fijarse en la pendiente de una curva para saber si es elástica?',
  'Porque la elasticidad depende también del punto (P/Q) y de las unidades',
  'Porque la pendiente siempre es negativa',
  'Porque la elasticidad no tiene relación con la pendiente',
  'Porque la pendiente cambia a lo largo de una recta',
  'La elasticidad es una medida relativa (en porcentajes); la pendiente depende de las unidades de medida.')
N('Demanda Qd = 60 − P, oferta Qs = 2P. ¿Cuál es el excedente del productor en el equilibrio?',
  '400', '800', '200', '1200',
  'Equilibrio: 60 − P = 2P → P = 20, Q = 40. EP = ½ · 40 · 20 = 400 (la oferta parte de P = 0).', 0.5 * 40 * 20)
C('¿Qué ocurre con la curva de demanda de un bien si se publica que su fabricación genera graves daños ambientales y a los consumidores les importa?',
  'Se desplaza a la izquierda por un cambio de preferencias',
  'Se mueve a lo largo de la curva hacia una menor cantidad',
  'Se desplaza a la derecha',
  'La oferta se desplaza a la izquierda',
  'La información y los gustos son determinantes de la demanda distintos del precio.')
C('Un análisis encuentra que una subida del precio del agua del 20 % redujo el consumo un 2 % el primer año y un 9 % a los cinco años. ¿Qué indica?',
  'La demanda es más elástica a largo plazo, aunque siga siendo inelástica',
  'La demanda pasó a ser elástica',
  'La medida no tuvo efecto',
  'La demanda es perfectamente inelástica',
  'Elasticidades aproximadas de 0,1 y 0,45: aumenta con el plazo, pero sigue por debajo de 1.')
C('¿Qué efecto tiene un control de precios por debajo del equilibrio sobre la calidad del bien a largo plazo?',
  'Tiende a reducirla, porque los productores ahorran costes al no poder subir el precio',
  'Tiende a aumentarla, porque hay más compradores',
  'No tiene efecto sobre la calidad',
  'Hace que la oferta se vuelva perfectamente elástica',
  'Con exceso de demanda, el vendedor puede vender igualmente aunque empeore la calidad (vivienda de alquiler controlada).')
N('Una demanda tiene elasticidad −1,5. Si el precio baja un 4 %, ¿cuánto cambia aproximadamente el gasto total?',
  '+2 %', '−2 %', '+6 %', '−6 %',
  'La cantidad sube un 6 % y el precio baja un 4 %: el gasto cambia aproximadamente 6 − 4 = +2 %.', 6 - 4)
