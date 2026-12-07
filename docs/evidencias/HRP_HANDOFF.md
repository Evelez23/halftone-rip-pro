# HRP — Documento de traspaso
### Para arrancar una conversación nueva (Claude u otra IA) sin perder el contexto de esta

Esta conversación fue muy larga y con mucho terreno recorrido — parte de eso fue encontrar
bugs reales, y otra parte importante fue encontrar que varios "arreglos" propios (míos)
rompieron cosas que no se veían a simple vista hasta probarlas con un archivo real. Este
documento existe para que la próxima sesión no repita esos mismos errores.

---

## 1. Qué es HRP

**Halftone RIP Pro** — programa de escritorio (Python/Flask + Ghostscript, corre en
Windows) para serigrafía/DTF: toma un `.ps`/`.pdf`, lo separa por color/plancha vía
Ghostscript (`tiffsep`), aplica semitono (halftone) propio en Python, y entrega TIFFs
listos para quemar pantallas. Objetivo: producto comercial — tiene que aguantar archivos
reales de clientes, no solo los que el desarrollador probó.

**Entorno de esta conversación:** sin Ghostscript instalado, sin acceso a red. Todo lo
verificado acá fue por lectura de código, matemática/simulación en Python, o **corridas
reales que el usuario ejecutó en su máquina Windows y me pasó el resultado.** Cualquier
cosa que diga "confirmado" en este documento tiene esa procedencia — nada se probó
"solo mirando el código" sin decirlo explícitamente.

---

## 2. Las 3 reglas que cuesta más caro olvidar

Estas tres aparecieron una y otra vez, cada vez que se ignoraron costó una ronda entera
de diagnóstico:

1. **Nunca aplicar un filtro genérico (blur, mediana, erosión, dilatación) sobre datos
   YA tramados (binarios, salida de `apply_halftone`).** Tiene que aplicarse sobre tono
   continuo, ANTES del tramado. Esto rompió el motor de puntos dos veces (blur → franja
   falsa en bordes duros; mediana → collar de puntos en bordes antialiaseados) antes de
   entender la regla.

2. **Nada se da por "arreglado" solo por revisión de código.** Necesita una corrida real
   contra Ghostscript. El override de `setscreen` se armó, se probó en casos controlados,
   pareció andar — y **rompió Ghostscript por completo** con un archivo real que tenía
   imágenes rasterizadas incrustadas. Se retiró por completo y no se debe reintentar sin
   poder probarlo contra Ghostscript de verdad.

3. **Desconfiar de cualquier IA (incluida otra sesión mía, o Gemini, o cualquier otra)
   que diga "corrí esto y me dio tal error" sin poder mostrar que tiene Ghostscript
   real disponible.** Pasó más de una vez en esta conversación: una IA reportó un error
   específico y detallado de una supuesta ejecución, y después, en la misma conversación,
   admitió no tener Ghostscript instalado. Cualquier diagnóstico de "ejecuté y pasó X"
   hay que pedirlo con evidencia (comando + output crudo), no aceptarlo narrado.

---

## 3. Estado actual del motor de semitono — CERRADO Y SÓLIDO

- **round / ellipse / line / square / diamond**: revertidos a la fórmula de coseno
  exacta de la versión de referencia (probada en producción, cero incidentes). NO
  tocar esto de nuevo salvo con muy buena razón y pruebas reales.
- **wasatch_dot**: fórmula propia (polinómica, sin la inestabilidad del motor
  geométrico viejo), pasó las pruebas de estrés, pero tiene menos horas de vuelo real.
  Recomendar round/square/diamond para trabajos críticos.
- **Ya NO existe** ningún suavizado (blur/mediana) en el pipeline de semitono — se
  sacó al revertir a coseno, no hace falta.

## 4. `setscreen` / LPI forzado por el documento — RETIRADO, y probablemente innecesario

- El override que neutralizaba `setscreen`/`sethalftone` del documento **se sacó por
  completo** después de que crasheara Ghostscript con un archivo real (`bluey_chinos3.ps`,
  documentos PS anidados vía `%%BeginDocument`).
- Evidencia real posterior (archivo `bluey1.ps`, que SÍ tiene `80 45 getspotfunction
  setscreen` embebido) mostró que **sin el override, el LPI configurado en HRP igual
  gana** — probablemente porque `tiffsep` es un dispositivo de tono continuo (8-bit) y
  no necesita aplicar el screening del documento como lo haría un dispositivo bilevel.
- **No reintentar el override sin acceso real a Ghostscript para probarlo.** Si el
  problema reaparece con algún archivo de cliente, la mitigación validada es recomendar
  reexportar como PDF/X-4 en vez de imprimir vía PPD — evita el mecanismo de raíz sin
  tocar código riesgoso. (Ver sección 7 — esto NO es universal, ver el caso Photoshop.)

## 5. Tamaño de página mixto — RESUELTO

- `detect_mixed_page_sizes()` en `app.py` detecta, por texto (sin Ghostscript), si un
  `.ps` tiene páginas de tamaño distinto (causa real de un crash de Ghostscript con
  `-dFIXEDRESOLUTION`). Corta ANTES de llamar a Ghostscript con un mensaje claro.
- Importante: **excluye `%%BoundingBox` dentro de `%%BeginDocument`** (imágenes
  incrustadas, dan falso positivo) **pero NO excluye `CustomPageSize`** de ahí adentro
  — porque `%%BeginDocument` NO es un sandbox de ejecución real en PostScript, un
  `setpagedevice` ahí adentro se ejecuta igual. Esta distinción costó un ida y vuelta
  entero, no simplificarla si se toca este código.
- Aplicado en los dos caminos: proceso normal (`tiffsep`) y modo Flat (`pdfwrite`).

## 6. Rendimiento — mejorado, con causa real identificada

- Había hasta 4 llamadas a Ghostscript separadas solo para detectar tamaño de página
  (2 en `estimate_job_memory`, 2 en `process_with_tiffsep`, una de ellas con resultado
  descartado sin usar — bug real, corregido). Reemplazadas por `_fast_detect_size_pts()`
  (lectura de texto, milisegundos) con Ghostscript como respaldo solo si el texto falla.
- Medido en un trabajo real (12 placas): overhead de detección bajó de 52.1s a 19.3s.
- **El tiempo de renderizado real de Ghostscript (200+ segundos en trabajos grandes) no
  se tocó — es trabajo genuino, no desperdicio.** No confundir "se puede optimizar la
  detección" con "se puede acelerar el RIP en sí" — son cosas distintas.

## 7. PDF vs PS — NO hay una regla universal, depende del flujo de origen

- Para archivos exportados vía **Illustrator → Imprimir → PPD**, PDF/X-4 evita el
  problema del `setscreen` embebido — confirmado con casos reales.
- Pero para el flujo **Photoshop multicanal (sin CMYK, solo canales spot) → guardar
  .eps → colocar en Illustrator → exportar**, pasa lo CONTRARIO: el PDF/X-4 pierde la
  mayoría de los canales Pantone (quedan solo marcas de registro), mientras que
  exportar a PS desde el mismo Illustrator conserva todo. Causa sospechada: Illustrator
  simplificando/descartando canales al intentar cumplir las reglas estrictas de
  color del estándar PDF/X-4 con una construcción de color atípica (EPS sin ningún
  canal base). **No confirmado con el archivo fuente real** — quedó pendiente que el
  usuario pruebe 3-4 archivos más con el mismo flujo para confirmar el patrón.
- **Conclusión operativa: no recomendar "PDF/X-4 siempre" ni "PS siempre" como regla
  general — depende de cómo se construyó el archivo.** Si vuelve a aparecer una duda
  de este tipo, preguntar primero por el flujo de exportación completo antes de opinar.

## 8. Bug de color Pantone — RESUELTO

- HRP tiene un sistema real (no hackeado) para resolver colores desde una librería
  ASE/ACB que el usuario importa — vive en el navegador (`ColorLibraryManager.js`,
  `ColorResolver.js`), y si encuentra un match real, le gana al color "inventado" que
  el backend Python genera por hash cuando no reconoce el nombre (fallback intencional
  para no depender de datos propietarios de Pantone — decisión de diseño correcta por
  motivos legales, no tocar esa parte).
- El bug real: Photoshop numera los canales en modo multicanal ("5. PANTONE 106 C"), y
  ese prefijo rompía el matching contra la librería importada (nunca se sacaba antes de
  comparar). Arreglado en `ColorLibraryManager.js` (`stripSequencePrefix`), probado
  contra el caso real y contra que no rompiera Pantones legítimos que empiezan con
  número sin separador (ej. "1235 C"). **Confirmado por el usuario que funciona.**

## 9. UX — varios ajustes chicos, todos verificados

- El panel de progreso se movió de la columna derecha a estar entre "2. Configuración
  de Semitono" y "3. Separaciones Generadas" — el usuario pidió ver la actividad real
  mientras procesa, no solo un spinner.
- Scroll automático al panel de progreso tanto al arrancar como al fallar (antes solo
  pasaba en error, y ni siquiera consistentemente).
- Scroll automático a "Separaciones Procesadas" al terminar (antes podía aterrizar en
  cualquier punto de la pestaña de preview, confuso para un usuario nuevo).
- Sugerencia de PDF/X-4 agregada de forma contextual en los mensajes de error de
  Ghostscript (no solo como tip aleatorio) — con el matiz de la sección 7 en mente si
  se vuelve a tocar este texto.

---

## 10. Infraestructura de pruebas — usar esto antes de tocar código de nuevo

**`HRP_REGRESSION_MATRIX_v0.1.md`** — lista de casos de prueba reales con su resultado
conocido. Antes de cualquier cambio: correr los casos relevantes, confirmar que
siguen en PASS. Después del cambio: repetir. Si algo que estaba en PASS pasa a FAIL,
el cambio se revisa antes de seguir — sin excepciones, sin "pero mejoró el otro caso".

**`hrp_check_output.py`** — mide LPI real desde los TIFF de salida (método: distancia
al vecino más cercano entre puntos aislados — el FFT resultó ambiguo con el motor de
coseno, no usarlo). Lee `job_meta.json` automático si está al lado del TIFF (evita
errores de tipeo). Filtra candidatos por uniformidad de área para no confundir texto
de registro o bordes de diseño con trama real — igual así, si marca "confianza baja",
conviene mirar el recorte a mano antes de asumir que HRP está mal.

**Archivos de prueba reales ya recolectados** (deberían seguir disponibles en la
carpeta de trabajo o se le pueden volver a pedir al usuario): `bluey1.ps`, `chinos.ps`,
`blue_chinos2.ps`/`bluey_chinos3.ps` (mismo archivo, nombres distintos), `DOÑA.PS`,
`vector.ai` + variantes PS, `jugadores.ps`, y los tres zips `OVERPRINT-001`/`PDF-001`
(`margarita`)/`TRANS-001`.

**Balance acumulado al cierre de esta conversación: 39+ canales verificados en 8+
trabajos reales — LPI real siempre coincidiendo con el configurado, nunca con el LPI
que traía el archivo ni con texto de registro/decorativo.**

---

## 11. Roadmap — `HRP_SERIGRAPHY_CORE_v1.md`

Documento de auditoría completo, sección por sección (Rendering, Screening, Color
Separation, Print Compensation/TVI, Registration/choke, Underbase, Preview, Output,
QA), cada función marcada 🟢 (probado real) / 🟡 (código existe, sin verificar con
archivo real) / 🔴 (no existe). Este documento se escribió ANTES del bug de color
Pantone y del hallazgo PDF-vs-Photoshop — convendría agregar esas dos filas si se
retoma.

**Prioridad acordada para lo que sigue (no DTF todavía):**
1. TVI/compensación de ganancia de punto — el usuario tiene una técnica real de campo
   (multiply×3 en Photoshop sobre el canal negro) que aproxima una curva de potencia;
   diseño acordado: curvas **por canal** (no global), agrupadas por rol de placa
   (BASE/CMYK/BLACK/SPOT) más un balde por oscuridad para spots sin rol fijo, perfiles
   guardables por taller. Importante: "simular oscurecimiento" y "compensar antes de
   imprimir" son operaciones **matemáticamente inversas**, no el mismo % con signo
   contrario — si la curva de simulación es `x³`, la de compensación real es `x^(1/3)`,
   no "restar el mismo %". Ya se explicó y quedó acordado con el usuario.
2. Choke/spread/underbase — arquitectónicamente posible sin romper el diseño de bajo
   consumo de RAM (existe un punto en el pipeline donde todos los canales de tono
   continuo conviven en memoria antes del loop que los tramifica uno a la vez y los
   borra) — pero es una operación multicanal nueva, no una función más del mismo
   tamaño que agregar una curva por canal. Dimensionar en consecuencia.
3. DTF — deliberadamente afuera de v1. Hay una idea de "borrador no destructivo sobre
   máscara por canal" bien pensada (con la advertencia de que el fondo no vive solo en
   K si la foto tiene color, y que el White/underbase tiene que respetar la misma
   máscara que el usuario borra en K, si no queda un parche blanco donde no debería).

---

## 12. Archivos entregados en esta conversación (deberían estar en poder del usuario)

- `HRP_corregido.zip` — el código completo, con todos los fixes de este documento
  aplicados.
- `HRP_SERIGRAPHY_CORE_v1.md` — el roadmap/auditoría (sección 11).
- `HRP_REGRESSION_MATRIX_v0.1.md` — la matriz de pruebas (sección 10).
- `hrp_check_output.py` — el script de medición (sección 10).

---

## 13. Cómo arrancar la próxima conversación

Empezar subiendo este documento entero. Si es para seguir construyendo (TVI, choke,
underbase): confirmar primero que la matriz de regresión sigue en PASS con el
`HRP_corregido.zip` actual antes de escribir una sola línea nueva. Si es para
investigar un bug nuevo: pedir siempre el archivo real (no solo la descripción del
síntoma) y el log de consola completo antes de proponer una causa — la mitad de los
"bugs" de esta conversación resultaron ser el script de medición, no HRP, y solo se
supo mirando el archivo real, nunca adivinando.
