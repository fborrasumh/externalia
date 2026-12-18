# ExternalIA

Laboratorio de economía y política ambiental para la asignatura 1578 (Grado en Ciencias Ambientales, Universidad Miguel Hernández de Elche). Aplicación web de un solo fichero, en español, inglés y portugués.

**Usar la app:** https://fborrasumh.github.io/externalia/

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25371123.svg)](https://doi.org/10.5281/zenodo.25371123)

## Para el alumnado

- **Laboratorio:** cinco simuladores (mercado, externalidad e impuesto pigouviano, permisos negociables, coste de viaje y descuento). Primero se predice y después se busca la solución.
- **Problemas:** 13 tipos con datos nuevos en cada intento. El código calcula la solución y reconoce los errores típicos.
- **Temas:** apuntes de los nueve temas de teoría de la guía docente, cada uno con sus ideas clave y un acceso directo a practicarlo.
- **Test:** banco de 500 preguntas (unas 55 por tema, 111 con cálculo), con repaso espaciado, filtro por tema y explicación de cada respuesta.
- **Simulacro:** 20 preguntas de teoría, 10 de prácticas y 4 problemas, con la puntuación y la penalización de la guía docente.
- **Programa electoral:** fichas por medida y preguntas para ensayar la defensa.
- **Progreso y entrega:** dominio estimado, calculadora de nota con las reglas de la guía y descarga de la entrega cifrada.

## Para el profesorado

1. Abre **Panel del profesorado**, crea una clase y elige una contraseña (mínimo 12 caracteres).
2. Comparte el enlace de la clase con el alumnado y descarga la **copia de la clase**.
3. Recoge los JSON (por ejemplo, en una tarea del campus virtual) y cárgalos todos a la vez.
4. Revisa la nota propuesta de cada estudiante, cámbiala si hace falta y confírmala. Exporta las notas (CSV) y los informes (Word).

La nota propuesta se calcula volviendo a corregir todas las respuestas, sin fiarse de los resultados que trae el fichero. Los pesos se pueden cambiar. La guía docente no asigna puntos a esta app: decide el profesorado si cuenta.

## Cómo protege la contraseña

- Cada clase tiene un par de claves (ECDH P-256). El enlace lleva solo la pública. La privada se guarda cifrada con AES-GCM y una clave derivada de la contraseña (PBKDF2-SHA-256, 600 000 iteraciones).
- Cada entrega se cifra en el navegador del estudiante. Sin la contraseña no se puede abrir.
- Las entregas cargadas y las notas se guardan cifradas. El panel se bloquea tras 15 minutos sin uso.
- **Si se pierde la contraseña, no se puede recuperar nada.**

## Límites

- Quien conozca el código puede fabricar actividad falsa antes de cifrarla, y cualquiera con el enlace de la clase puede cifrar un fichero con otro nombre. Los avisos del panel son señales, no pruebas. Conviene recoger los ficheros donde el estudiante se identifique.
- Los apuntes, las preguntas, los problemas y la rúbrica son un borrador pendiente de revisión por el profesorado.
- Los apuntes y el banco de preguntas están solo en español, el idioma de la asignatura; la interfaz está en español, inglés y portugués.
- Las preguntas sobre temas de actualidad que se tratan en clase no están en la app: se dejan para el examen, como premio a la asistencia.
- Los modelos son lineales y los datos, ficticios.
- No se ha medido si la app mejora el aprendizaje.

## Cómo se usa la IA

Es opcional y con la clave de cada persona (OpenAI, Google Gemini o Anthropic Claude). Solo da pistas en los problemas y hace preguntas sobre el programa electoral. No recibe la solución, no corrige, no pone notas y no redacta trabajos: la guía docente penaliza el uso de IA por encima del 20 %.

## Privacidad

La actividad y la clave de IA se guardan solo en el navegador. Antes del primer envío a la IA se muestra lo que sale, con correos, teléfonos, DNI y el nombre enmascarados.

## Adaptarla a otra asignatura

Cambia `src/curriculum.js` (guía y unidades), `src/temas.js` (apuntes) y los problemas y simuladores de `src/nucleo.js`. Las preguntas se escriben en `banco/t1.py` … `banco/t9.py` (la correcta va primero; las de cálculo llevan su comprobación en Python) y `python3 banco/build.py` genera `src/banco.js` tras comprobar enunciados repetidos, opciones repetidas y que la correcta no destaque por larga. Después ejecuta `python3 build.py`. Pruebas: `node tests/nucleo_test.js` y `python3 tests/smoke_test.py`.

## Versiones

- **1.1.0** (18/12/2026): apuntes de los nueve temas; banco de 500 preguntas más exigentes (antes 36), con filtro por tema y progreso por tema en la app y en el panel.
- **1.0.0** (17/12/2026): primera versión.

## Autoría

Fernando Borrás Rocher y Francisco José del Campo Gomis (Universidad Miguel Hernández de Elche). Construida a partir de la Guía Docente 2026-2027 de la asignatura 1578, Economía y Política Ambiental (UMH).

ORCID: Fernando Borrás Rocher [0000-0002-5519-4573](https://orcid.org/0000-0002-5519-4573) · Francisco José del Campo Gomis [0000-0003-2302-5473](https://orcid.org/0000-0003-2302-5473)

## Cómo citar

Borrás Rocher, F. y del Campo Gomis, F. J. (2026). *ExternalIA* (v1.1.0) [Software]. https://doi.org/10.5281/zenodo.25371123

## Licencia

MIT. Véase [LICENSE](LICENSE).
