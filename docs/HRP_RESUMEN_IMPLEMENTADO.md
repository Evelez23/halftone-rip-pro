# HRP — Resumen de lo implementado y verificado

Fecha de corte: 12 de diciembre de 2026. Fecha límite comercial: 24 de diciembre de 2026.

**Nota de fuentes:** lo que aquí figura como verificado procede de informes de Antigravity con salida de pruebas, capturas y hashes. No se ha observado el disco de Elmer directamente. Cada punto indica su estado.

---

## 1. Licencias y demo — VERIFICADO

- Clave pública `k1` colocada en `hrp_client/public_keys.py` (una línea). 32 bytes, válida.
- `lic.json` (HRP-DEV-0001, firmada con k1): firma verificada. Una alteración se rechaza.
- Flujo completo comprobado sobre el archivo real: demo vencido bloquea el procesado (403, `be.trialExpired`); resultados anteriores siguen accesibles; instalación de licencia (200); procesado tras activar (200).
- Modelo comercial: compra única, perpetua para la generación mayor; mantenimiento de 12 meses desde la primera activación que cubre parches; versión mayor nueva requiere licencia nueva.
- `tests/test_hrp_license.py`: 45/45.

**Causa del bloqueo inicial:** el error de sintaxis en `public_keys.py` (`LICENSE_PUBLIC_KEYS: = {}`) dejaba inactivos los servicios de licencia. No era solo el vencimiento del demo.

## 2. Interfaz — VERIFICADO

- Menú `☰` en la barra superior con Actualizaciones, Feedback y Licencia. Teclado y Esc verificados.
- Steppers (`+`/`−`): antes no tenían manejador (`bindStepperEvents` se mencionaba pero no existía). Ahora hay un único manejador delegado que respeta límites y dispara `input` y `change`.
- Modal «Acerca de»: fechas de activación y mantenimiento leídas desde `license.license.*`. Texto «Desarrollado por ZIVAH Labs», sin país ni correo.
- Campo de licencia: placeholder con la estructura real del archivo.
- Botones FÍSICO y PIXEL eliminados de la vista compuesta. La escala física queda fija. Sin cambio de tamaño en pantalla; ampliación 1:1 intacta.
- `tests/test_hrp_ui_integration.py`: 16/16.

## 3. Textos y avisos — VERIFICADO

- Aviso de PNG corregido en `es.js`, `en.js` e `index.html`. Ya no menciona «PNG exportado»; dice que los archivos descargables (TIFF y PDF) conservan la trama exacta.
- Nombre comercial: «ZIVAH Labs», sin sufijo legal mientras no esté constituida. El país no aparece en la interfaz; sí debe aparecer en términos legales y factura, según consejo contable.

## 4. Comparador de análisis — PARCIAL

- **H11 cerrado:** en modo densidad (`density_mode=True`) la trama de 37 px ya no se borra antes de medir. La regresión del modo no denso se comparó contra `app.py` del `.rar` y es idéntica en tres fixtures.
- **B1–B2 aplicados:** `resolve_separation_color` con el orden de autoridad: biblioteca exacta, biblioteca laxa, `ps_color_hex`, resolución genérica. `get_color_for_separation` conserva su firma.
- **Pendiente:** B3 (`ColorResolver.js`, `preview.js`, `ProviderRegistry`). Precedencia aprobada: la biblioteca del cliente siempre antes que cualquier proveedor. Problema conocido: `preview.js` sobrescribe el color del backend con el de `ColorResolver`. Decidido hacerlo después del `.exe`.
- **Pendiente (orientativo):** H2, H3, H4 y H8 siguen como `xfail`. H3 y H4 requieren criterio de confianza, no solo umbrales.
- Estado de pruebas: comparador 22 pasan + 9 xfail; H11 5/5.

## 5. Asistente de color — INTEGRADO

- Endpoint `POST /api/color_advisor` añadido tras `/api/analyze_knockout`. Módulo `backend/color_advisor.py` (excepción registrada en el handoff).
- Libre, sin control de licencia. Verificado que no está en `GATE_RULES` ni en `_HRP_PROTECTED_RULES`.
- Validado solo con separaciones sintéticas. Umbrales provisionales. Pendiente calibrar con 8–10 trabajos reales.
- `tests/test_color_advisor.py`: 29/29.
- **Pendiente:** `backend.color_advisor` en `hiddenimports` del spec, en la fase del `.exe`.

## 6. Tamaño de página en PostScript — VERIFICADO

- **Causa:** HRP usaba `%%BoundingBox` (área del contenido) como tamaño de página. Eso producía un falso error de «páginas de tamaño distinto» y podía recortar el lienzo.
- **Corrección:** tamaño desde `CustomPageSize` con `math.ceil`; si no existe, `%%PageBoundingBox`; `%%BoundingBox` solo como último recurso.
- **Archivo afectado** (`S23LW552CAD6`): lienzo pasa de 1296 a 1332 pt, sin falso error. Procesado sobre copia aislada.
- **Sin recorte:** márgenes de tinta medidos en las 7 placas; el mínimo es 26.76 pt.
- **Pruebas:** `tests/test_ps_page_size_detection.py`, 7/7 (casos A–G).
- **Decisión tomada:** `math.ceil` en lugar de `round`. Mantiene los tamaños que HRP ya usaba en `gigate_prueba` y `pruebagitante3`.

## 7. Modo de fusión por placa y base por cobertura — IMPLEMENTADO

- **Modelo físico acordado:** las tintas son traslúcidas por naturaleza. La base blanca y el bloqueador crean una capa opaca que evita que la tinta caiga directamente sobre la tela. Sin base, la tinta se multiplica con la tela (un amarillo sobre negro queda verdoso y apagado).
- **Selector por placa** (Normal / Multiplicar) junto al deslizador de opacidad. La opacidad sigue actuando sobre el modo elegido.
- **Atajo global** «Spots → Normal / Multiplicar», solo en OVERPRINT; no sobrescribe las placas que el operario cambió a mano.
- **Detección de base:** por nombre (palabra completa, sin `b` ni `white` sueltos) y por cobertura (placa blanca con nombre genérico que cubra ≥ 80 % de la tinta de cada spot).
- **Aviso visible** en la vista compuesta cuando hay spot sin base en multiplicar.
- **KNOCKOUT** sigue forzando `source-over`.
- **Verificado en navegador aislado:** caso sintético con y sin base; atajo global; `S23LW552CAD6` antes y después.
- **Pruebas:** `tests/test_composite_blend_and_base.py`, 5/5.
- **Pendiente:** caso de cobertura de 79 % y 81 %; confirmación de la lógica de dibujo con `tests/ui_jsdom/`.

## 8. Pruebas pendientes de ejecutar

- `tests/ui_jsdom/`: 11 pruebas de navegador sin ejecutar porque falta el paquete `jsdom`. Son el único cubrimiento automático de la lógica de dibujo de `preview.js`.

## 9. Mensajes de consola — PENDIENTES

- `Blocked script execution in 'about:blank'`: procede de `specPreviewFrame` (iframe sandboxed sin `allow-scripts`). Al cerrar, `closePreview()` pone `src='about:blank'`. Propuesta: quitar el atributo `src` en lugar de navegar a `about:blank`. Pendiente de autorizar y probar.
- `message channel closed`: no hay listeners de mensajes del navegador en el código de HRP. Probablemente una extensión. Prueba pendiente: abrir HRP en incógnito sin extensiones.
- `503` en `/api/hrp/updates/check`: esperado. No hay URL de servicios configurada (`HRP_SERVICES_URL`). Se resolverá al existir el servidor.

## 10. Visual Integrity — PENDIENTE DE AUDITAR

Problemas detectados en la interfaz (no corregidos):
- Muestra texto técnico crudo (`de_mas_px=30724`).
- Muestra porcentajes («Coincidencia 84.7 %», «Tinta de más 9.2 %», «Visual Integrity 75 %») que pueden leerse como exactitud de impresión, lo que contradice el principio acordado.
- Se desconoce si el modo de fusión nuevo altera el análisis. Hay que auditar `captureCompositeForAnalysis()` antes de cambiar textos.

Propuesta: auditoría de solo lectura primero; después, quitar porcentajes de cabeceras y tarjetas, usar escala cualitativa y explicar el alcance del análisis.

## 11. Trabajos y archivos — ESTADO

- Limpieza automática de 24 horas: borra `.ps` antiguos. Se perdieron los originales de algunos trabajos. Pendiente decidir si guardar copia antes de borrar.
- Advertencia de cierre brusco al arrancar: pendiente de confirmar con Elmer.
- Log de TIFF cuenta 28 cuando hay 35 en disco: cosmético, pendiente.
- Morfología lenta en fingerprint (45 s): pendiente de optimizar.

## 12. Lo que bloquea la venta — PENDIENTE, PRIORIDAD ALTA

1. **Ejecutable (`.exe`):** copia del spec con `hrp_client`, `cryptography` y `backend.color_advisor` en `hiddenimports`; build en carpeta aparte; prueba en directorio aislado y en equipo limpio. Quedan doce días.
2. **Decisiones comerciales de Elmer:** plataforma de venta (merchant of record recomendado), correo que entrega `lic.json`, precio.
3. **Sitio web de HRP:** términos, licencia, privacidad, reembolso, contacto. Dominio y correo pendientes.
4. **Consulta contable en Honduras** antes de la primera venta (RTN, facturación internacional).
5. **Calibración del asistente de color** con 8–10 trabajos reales.

## 13. Documentos de referencia

- `HRP_ESTADO_ACTUAL.md`: estado vigente, obsoleto y pendiente (generado anteriormente).
- `HRP_actualizacion_asistente_color/`: paquete de integración del asistente.
- No usar como base: `HRP_Etapa_1_rev3.zip` y sus parches; `kit_asistente_color.zip`; builds de 14/11; `trial.py` (sistema beta anterior).

## 14. Correcciones de afirmaciones previas

- Se corrigió la frase de `HRP_ESTADO_ACTUAL.md` que decía que el asistente estaba en `GATE_RULES`. No está.
- Se corrigió la explicación sobre borrar `beta_trial.json`: en el diseño vigente, borrar archivos locales no reinicia el demo (las anclas lo impiden).
- Se aclaró el papel de la base en la vista compuesta: la base da opacidad a la tinta; no la hace traslúcida.
