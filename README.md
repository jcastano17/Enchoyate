# Enchoyate

Repositorio de trabajo de la aspiración de Edinson de Jesús «Encho» Ledesma Marenco a la Alcaldía de Tenerife (Magdalena), en las elecciones del 31 de octubre de 2027.

La investigación usa fuentes públicas, verificadas por cruce de fuentes, con fecha de corte del 3 de diciembre de 2026. Dos datos vienen del equipo de campaña (3 de diciembre de 2026): la confirmación de la identidad del candidato y que hoy no es concejal; están por confirmar la fecha de su renuncia y la de su aceptación. Las secciones «Análisis» y el programa son interpretación o propuestas para discutir. Es material interno de análisis para el equipo, no propaganda electoral.

## Por dónde empezar

1. [Resumen ejecutivo](RESUMEN-EJECUTIVO.md): la decisión urgente, la aritmética electoral, el mapa político, las brechas del municipio y los próximos 90 días.
2. [Preguntas pendientes](candidato/preguntas-pendientes.md): lo que solo el candidato y el equipo pueden responder, por orden de prioridad.
3. [Alternativas de partido](electoral/alternativas-de-partido.md): qué aval puede buscar el candidato según la fecha de su renuncia al Concejo.

## Contenido

| Carpeta | Documento | Para qué sirve |
|---|---|---|
| `candidato/` | [perfil-publico.md](candidato/perfil-publico.md) | Lo que dicen las fuentes públicas sobre el candidato: trayectoria, votaciones, Concejo, prensa y vacíos |
| | [preguntas-pendientes.md](candidato/preguntas-pendientes.md) | Lista de trabajo para resolver con el equipo |
| `legal/` | [marco-legal-y-calendario-2027.md](legal/marco-legal-y-calendario-2027.md) | Calendario electoral, requisitos, inhabilidades, doble militancia, inscripción, financiación y garantías |
| `electoral/` | [historia-electoral.md](electoral/historia-electoral.md) | Resultados de Tenerife desde 2011: alcaldía, Concejo, Congreso y Presidencia |
| | [panorama-politico-2027.md](electoral/panorama-politico-2027.md) | Actores, grupos y posibles rivales rumbo a 2027 |
| | [mapa-politico-magdalena.md](electoral/mapa-politico-magdalena.md) | Las 30 alcaldías, la Gobernación, la Asamblea y el Congreso en el Magdalena |
| | [alternativas-de-partido.md](electoral/alternativas-de-partido.md) | Rutas de aval: la U, otro partido, coalición o firmas, con su viabilidad legal y política |
| `datos/` | [alcaldes-magdalena-2024-2027.csv](datos/alcaldes-magdalena-2024-2027.csv) | Base de las 30 alcaldías: alcalde, aval, votación, segundo lugar, novedades, fuente y estado de verificación |
| `mapa-interactivo/` | [README.md](mapa-interactivo/README.md) | Página con el mapa de las 30 alcaldías por forma de aval y por partido, ficha por municipio y lectura para Tenerife; `build.py` la arma con el CSV y los textos de la carpeta |
| `diagnostico/` | [01-territorio-poblacion-e-identidad.md](diagnostico/01-territorio-poblacion-e-identidad.md) | Territorio, corregimientos, población e identidad |
| | [02-indicadores-sociales.md](diagnostico/02-indicadores-sociales.md) | Pobreza, salud, educación, agua, vivienda y servicios |
| | [03-economia-ambiente-y-seguridad.md](diagnostico/03-economia-ambiente-y-seguridad.md) | Economía, río, riesgo, ambiente, conflicto y seguridad |
| | [04-finanzas-y-gestion-publica.md](diagnostico/04-finanzas-y-gestion-publica.md) | Ingresos, gasto, deuda, desempeño fiscal, contratación y gestión |
| `comunicaciones/` | [contexto-mediatico-y-agenda-ciudadana.md](comunicaciones/contexto-mediatico-y-agenda-ciudadana.md) | Medios, redes, temas de conversación y agenda ciudadana |
| `programa-de-gobierno/` | [estructura-propuesta.md](programa-de-gobierno/estructura-propuesta.md) | Borrador de estructura del programa 2028-2031, para discutir |

## Cómo se hizo

- **Investigación y verificación.** Cada tema lo investigó un agente con fuentes públicas (Registraduría, DANE, DNP, Contraloría, SECOP, Consejo de Estado, prensa nacional y regional). Otro agente revisó cada hallazgo contra fuentes independientes y lo marcó como confirmado, corregido, refutado, no verificable o en disputa. Los documentos usan solo lo que pasó esa revisión, o lo señalan.
- **Preconteo y escrutinio.** Las votaciones son de preconteo, salvo que el texto diga escrutinio.
- **Hechos y análisis.** Las secciones marcadas como «Análisis» son interpretación o propuesta, no hechos.
- **Revisión cruzada.** Un pase final comparó los documentos entre sí. Las diferencias detectadas se anotan en las secciones «Por verificar» de los documentos, y puede quedar alguna sin corregir. Donde un documento contradiga los hechos confirmados por el equipo (lista «Ya resueltas por los hechos verificados» en [candidato/preguntas-pendientes.md](candidato/preguntas-pendientes.md)), prevalecen esos hechos.
- **Mapa interactivo.** Para verlo, sirve la carpeta por HTTP (`python3 -m http.server` dentro de `mapa-interactivo/`) y abre `index.html`. Si cambian el CSV, `titulo.txt` o `secciones.html`, reconstrúyelo desde la raíz con `python3 mapa-interactivo/build.py`.

## Reglas del repositorio

- Nada de datos personales: ni cédulas, ni teléfonos, ni direcciones, ni vida privada de nadie.
- Las controversias sobre otras personas van atribuidas a su fuente y con su estado (denuncia, investigación, decisión en firme). Se presume la inocencia.
- Cada cifra lleva su fuente y su fecha. Si un dato cambia, se actualiza el documento y la fecha de corte.
- Las decisiones legales (partido, inscripción, inhabilidades) requieren concepto de un abogado electoral antes de actuar.

## Datos y licencias

- Límites municipales: DANE, Marco Geoestadístico Nacional, vía geoBoundaries (CC BY 4.0).
- Resultados electorales: Registraduría Nacional del Estado Civil (datos públicos), consultados directamente o a través de medios que publican sus boletines.
- Las demás fuentes están enlazadas en cada documento.
