# HRP — Registro de avances

Solo se añaden entradas (la más reciente arriba). Cada entrada: fecha, qué se hizo, evidencia y estado con etiquetas:
**probado y aprobado / fallido / no ejecutado / simulado** · y la certeza: **VERIFICADO** (revisado directamente en código o evidencia) / **VERIFICADO POR EL DUEÑO** (prueba o resultado confirmado directamente por el propietario) / **REPORTADO** (lo comunica un agente, sin verificación independiente) / **PENDIENTE**. Un lote puede quedar además **ACEPTADO CON RESERVAS** (aceptado por el dueño con limitaciones expresas).

## 2026-12-07 — Documentación de previsualización, salidas de producción y T1

- **Arquitectura de previsualización y salidas:** se añadió `docs/ARQUITECTURA_PREVISUALIZACION_Y_SALIDAS.md`. Registra la ruta auditada TIFF maestro → PNG de visualización/miniaturas y las salidas descargables TIFF/PDF; documenta los límites de miniaturas (800 px) y canvas (1200 px), el efecto del reescalado en tramas finas y la diferencia entre simulación visual y cambios aplicados al raster de producción. La descripción se basa en la auditoría de código reportada el 2026-12-06; no representa una nueva ejecución de pruebas.
- **Hallazgo de T1:** la nota `rip.processingNote` decía que existía un «PNG exportado». La auditoría reportó que no hay descarga/exportación PNG de separaciones: `/api/sep_image` sirve un PNG para visualización (`as_attachment=False)); los resultados descargables son TIFF y PDF.
- **Cambio T1:** el dueño compartió un diff que sustituye esa afirmación por referencias a TIFF y PDF en `static/js/core/language/translations/es.js`, `static/js/core/language/translations/en.js` y `templates/index.html` (REPORTADO por diff recibido). No se reportaron cambios de lógica. **Verificación visual en español e inglés: PENDIENTE.** T1 no se declara cerrada hasta revisar ambas vistas.
- **Alcance:** esta documentación no implementa ni autoriza cambios en H11, B1–B3 ni en el defecto independiente de ZIP obsoleto tras `remove_channel`.

## 2026-11-28 — Sincronización documental: Lote 2.3 aceptado con reservas

- **Lote 2.3 (splash): ACEPTADO CON RESERVAS** por el dueño (decisión D-021; la aceptación se comunicó en conversaciones anteriores y no estaba registrada). Reservas:
  1. Suite completa de Windows: 695 aprobadas, 2 fallidas, 4 omitidas, 628 subtests aprobados (REPORTADO).
  2. Esa ejecución fue **anterior al último ajuste**.
  3. Después del último ajuste se ejecutaron 9 pruebas específicas, aprobadas (REPORTADO). La suite completa no se ha vuelto a ejecutar (PENDIENTE).
  4. Los 2 fallos CSRF conocidos se conservan por D-013; no están corregidos.
  5. La discrepancia entre los recuentos de 699 y 701 pruebas no quedó aclarada.
- **Atribución de resultados:** el resultado 695/2/4 pertenece a la suite completa de Windows durante el Lote 2.3, no a la Etapa 1. No hay evidencia en el repositorio del resultado de pruebas de la Etapa 1 (PENDIENTE de confirmación).
- **Parche del Lote 2.3:** `docs/evidencias/lote_2_3_vs_etapa1.patch (2)` es el parche acumulativo de **11 archivos** (224 610 bytes, SHA blob `61702bf88f106af98a6d086c8814d9def2c9ddb7`; VERIFICADO). Su última actualización solo modificó `startup_splash.py` y `tests/test_startup_splash.py` (VERIFICADO por comparación con `lote_2_3_vs_etapa1.patch`, 223 569 bytes).
- **Correcciones a este registro y al plan:** D-013 y D-014 pasan a DECIDIDA sin ambigüedad; D-015 a D-020 siguen ABIERTAS; el criterio de rendimiento (≤ 20 % sobre Python) tiene ahora un protocolo en el plan maestro, sección 7, **pendiente de ejecución**.

## 2026-11-28 — Revisión del Lote 2.3, HRF y preparación del Lote 2.4

- **Lote 2.3 (splash):** suite completa en Windows (anterior al último ajuste): 695 pasadas, 2 fallidas (CSRF conocidas), 4 omitidas, 628 subtests (REPORTADO). Capturas reales de WebView2 recibidas (544×331); el botón Cerrar del error se corrigió y se midió dentro de la ventana. Parche acumulativo de 11 archivos actualizado a 224 610 bytes; en esa actualización solo cambian `startup_splash.py` y su prueba (VERIFICADO). Falla simulada de `check_resources` inyectada por `qa_windows.py` (simulado). **Estado: ACEPTADO CON RESERVAS** (ver la entrada de sincronización más arriba; esta línea decía antes «cierre formal pendiente de confirmar por el dueño»).
- **Etapa previa HRF (v0.2):** timeout y cancelación con árbol de procesos corregidos; prueba con Ghostscript 10.07.1 y `.ps` de bucle infinito: sin procesos `gswin64c` residuales (REPORTADO por Antigravity), junto con 38 pruebas aprobadas (REPORTADO). Salida atómica del PDF, validación de entrada, `.ps` exclusivo. El dueño procesó 20 `.ps` reales de CorelDRAW e Illustrator sin problema (VERIFICADO POR EL DUEÑO; no implica auditoría independiente de los archivos). **Hallazgo:** BoundingBox desplazado recorta el contenido (VERIFICADO mediante prueba real; D-016 sigue ABIERTA). **Pendiente de comprobar:** borrar el archivo vacío `pythonhrf.py` del paquete; guardar copia del `HRF.rar` original; comparación de rendimiento Python frente a EXE (PENDIENTE, protocolo en el plan maestro, sección 7). La valoración de HRF como aceptable no autoriza a empaquetar ni distribuir.
- **Hallazgos de la revisión de Claude (código de la Etapa 1 y parches):** `installer.iss` aún dice `1.0.0-beta`; persisten nombres "Beta" (`HalftoneRIPProBeta.exe`, título, rutas); valores de respaldo `0.4.17` y `20260921-001` escritos a mano en `hrp_ui.js`; `BUILD_INFO.json` sin actualizar desde el paquete original; falta el endpoint `/api/hrp/updates/install`; `app.secret_key` fija en `app.py` (no usada para sesiones); una llamada a `pdfinfo` sin `CREATE_NO_WINDOW`; no existe ningún `.ico` ni `icon=` en `halftone_rip.spec`. Todo esto está recogido como tareas del Lote 2.4 o como decisiones abiertas.
- **Lote 2.4:** instrucción preparada (PyInstaller, versión 1.0.0, rendimiento multicolor, ícono). **No enviada ni autorizada todavía.**

## 2026-11-27 — Lotes 2.2 y 2.3 (Antigravity)

- Lote 2.2: integración de la interfaz (licencia, Feedback, encuestas, Crash Reporter, Update Manager), traducciones y pruebas — REPORTADO; los parches son acumulativos contra la Etapa 1, no se suman.
- Lote 2.3: `startup_splash.py` y cambios en `desktop_app.py`; capturas de Edge headless primero y WebView2 real después.
- Lote 2.1 (aislamiento de pruebas): el `RegistryAnchor` de las pruebas escribía en el Registro real de Windows; se redirigió a una subclave temporal (incluido en el parche 2.3). Punto a revisar: un envoltorio de `RegistryAnchor.read` en `conftest.py` adapta pruebas escritas para Linux en vez de adaptar las pruebas a Windows.

## 2026-11 — Etapa 1 (Claude)

- Módulos Python de licencias, Trial, Feedback, Crash Reporter, backend, Update Manager y privacidad, con documentación (`HRP_API_CONTRACTS.md`, `HRP_UPDATE_MANIFEST_SPEC.md`, `HRP_PRIVACY_DATA_MAP.md`, `HRP_LICENSING.md`, `HRP_ANTIGRAVITY_HANDOFF.md`, `HRP_ETAPA_1_INFORME_FINAL.md`).
- Prueba en Linux comunicada en el informe de Etapa 1 (REPORTADO; el registro de ejecución no está disponible aquí). Sin canal Beta en el cliente: solo se acepta el canal `production`.
- **Limitación conocida:** el diseño solo cubre descarga, verificación y respaldo; la instalación de la actualización quedó sin definir (D-017). Dejé sin documentar el análisis de la clave secreta fija que pedía el brief (D-015).

## Hito previo — Problema de rendimiento y ventana de Ghostscript (resuelto)

- Con 9 colores, HRP tardaba 14 min y dejaba la PC inoperable (Optiplex 9020, i7-4790, 16 GB). Correcciones: ocultar la ventana de Ghostscript (`CREATE_NO_WINDOW`), halftone por bloques y máximo 4 procesos en paralelo; también se corrigió "image has wrong mode" en archivos de 1 bit.
- Resultado: 9 colores en 4 min 7 s y 11 colores en 4 min 37 s en un i5-3570 de 8 GB; el cuello de botella pasó al disco duro.
