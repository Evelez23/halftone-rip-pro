# HRP — Registro de avances

Solo se añaden entradas (la más reciente arriba). Cada entrada: fecha, qué se hizo, evidencia y estado con etiquetas:
**probado y aprobado / fallido / no ejecutado / simulado** · y la certeza: **VERIFICADO** (revisado en código o evidencia) / **REPORTADO** (lo dice el informe de un agente) / **PENDIENTE**.

## 2026-11-28 — Revisión del Lote 2.3, HRF y preparación del Lote 2.4

- **Lote 2.3 (splash):** suite completa en Windows: 695 pasadas, 2 fallidas (CSRF conocidas), 4 omitidas, 628 subtests — probado y aprobado salvo los 2 CSRF. Capturas reales de WebView2 recibidas (544×331); el botón Cerrar del error se corrigió y se midió dentro de la ventana. Parche actualizado de 224 610 bytes: solo cambian `startup_splash.py` y su prueba (VERIFICADO). Falla simulada de `check_resources` inyectada por `qa_windows.py` (simulado). **Cierre formal pendiente de confirmar por el dueño.**
- **Etapa previa HRF (v0.2):** timeout y cancelación con árbol de procesos corregidos; prueba real con Ghostscript 10.07.1 y `.ps` de bucle infinito: sin procesos `gswin64c` residuales (REPORTADO, 38 pruebas aprobadas). Salida atómica del PDF, validación de entrada, `.ps` exclusivo. Probados por el dueño 20 `.ps` reales de CorelDRAW e Illustrator sin problema. **Hallazgo:** BoundingBox desplazado recorta el contenido (confirmado con prueba real; ver D-016). **Pendiente:** borrar el archivo vacío `pythonhrf.py` del ZIP; guardar copia del `HRF.rar` original.
- **Hallazgos de la revisión de Claude (código de la Etapa 1 y parches):** `installer.iss` aún dice `1.0.0-beta`; persisten nombres "Beta" (`HalftoneRIPProBeta.exe`, título, rutas); valores de respaldo `0.4.17` y `20260921-001` escritos a mano en `hrp_ui.js`; `BUILD_INFO.json` sin actualizar desde el paquete original; falta el endpoint `/api/hrp/updates/install`; `app.secret_key` fija en `app.py` (no usada para sesiones); una llamada a `pdfinfo` sin `CREATE_NO_WINDOW`; no existe ningún `.ico` ni `icon=` en `halftone_rip.spec`. Todo esto está recogido como tareas del Lote 2.4 o como decisiones abiertas.
- **Lote 2.4:** instrucción preparada (PyInstaller, versión 1.0.0, rendimiento multicolor, ícono). **No enviada ni autorizada todavía.**

## 2026-11-27 — Lotes 2.2 y 2.3 (Antigravity)

- Lote 2.2: integración de la interfaz (licencia, Feedback, encuestas, Crash Reporter, Update Manager), traducciones y pruebas — REPORTADO; los parches son acumulativos contra la Etapa 1, no se suman.
- Lote 2.3: `startup_splash.py` y cambios en `desktop_app.py`; capturas de Edge headless primero y WebView2 real después.
- Lote 2.1 (aislamiento de pruebas): el `RegistryAnchor` de las pruebas escribía en el Registro real de Windows; se redirigió a una subclave temporal (incluido en el parche 2.3). Punto a revisar: un envoltorio de `RegistryAnchor.read` en `conftest.py` adapta pruebas escritas para Linux en vez de adaptar las pruebas a Windows.

## 2026-11 — Etapa 1 (Claude)

- Módulos Python de licencias, Trial, Feedback, Crash Reporter, backend, Update Manager y privacidad, con documentación (`HRP_API_CONTRACTS.md`, `HRP_UPDATE_MANIFEST_SPEC.md`, `HRP_PRIVACY_DATA_MAP.md`, `HRP_LICENSING.md`, `HRP_ANTIGRAVITY_HANDOFF.md`, `HRP_ETAPA_1_INFORME_FINAL.md`).
- Probada en Linux. Sin canal Beta en el cliente: solo se acepta el canal `production`.
- **Limitación conocida:** el diseño solo cubre descarga, verificación y respaldo; la instalación de la actualización quedó sin definir (D-017). Dejé sin documentar el análisis de la clave secreta fija que pedía el brief (D-015).

## Hito previo — Problema de rendimiento y ventana de Ghostscript (resuelto)

- Con 9 colores, HRP tardaba 14 min y dejaba la PC inoperable (Optiplex 9020, i7-4790, 16 GB). Correcciones: ocultar la ventana de Ghostscript (`CREATE_NO_WINDOW`), halftone por bloques y máximo 4 procesos en paralelo; también se corrigió "image has wrong mode" en archivos de 1 bit.
- Resultado: 9 colores en 4 min 7 s y 11 colores en 4 min 37 s en un i5-3570 de 8 GB; el cuello de botella pasó al disco duro.
