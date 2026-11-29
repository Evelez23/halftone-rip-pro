# HRP — Plan maestro (fuente de verdad)

**Última actualización:** 2026-11-29 · **Responsable:** dueño de HRP
**Regla:** leer este documento, `DECISIONES.md` y las últimas entradas de `AVANCES.md` antes de cada sesión. Si hay contradicción, detenerse y señalarla; no resolver decisiones abiertas ni actuar fuera del lote autorizado.

## Bloque de arranque

```
Trabajas en Halftone RIP Pro (HRP) 1.0. Lee docs/00_PLAN_MAESTRO.md,
docs/DECISIONES.md y las últimas entradas de docs/AVANCES.md.
No decidas asuntos ABIERTOS ni modifiques archivos fuera del alcance autorizado.
Antes de actuar, resume lo entendido y cualquier objeción. Informa resultados como
VERIFICADO, VERIFICADO POR EL DUEÑO, REPORTADO o PENDIENTE; distingue probado,
fallido, no ejecutado y simulado. Detente al terminar el lote.
```

## 1. Productos y entradas

- **HRP:** aplicación Windows para separar colores y generar semitonos para talleres de serigrafía pequeños y medianos. Flask local dentro de PyWebView; funciona sin conexión. Datos en `%APPDATA%\\HalftoneRIPPro`, `%LOCALAPPDATA%\\HalftoneRIPPro` y `HKCU\\Software\\HalftoneRIPPro`.
- **HRF:** utilidad gratuita e independiente que convierte PostScript a PDF con Ghostscript; sin activación, Trial ni internet. Se prevé como componente opcional del instalador HRP.
- **Formatos:** HRP acepta `.ps` y PDF/X-4; HRF solo `.ps`. Ninguno acepta `.eps`.

## 2. Responsabilidades

| Responsable | Alcance |
|---|---|
| Claude | Código Python, contratos y pruebas; normalmente trabaja con ZIP entregado por el dueño. |
| Antigravity | Windows, splash, icono, PyInstaller, EXE, Inno Setup, accesos directos, desinstalador e instalación limpia. |
| ChatGPT | Planificación y revisión de apoyo; no sustituye la fuente de verdad ni la aprobación del dueño. |
| Dueño | Decide, autoriza cada lote y acepta cada cierre. |

## 3. Decisiones vigentes resumidas

- Un producto, dos estados: **Trial de 30 días** y **Full US$30, pago único**. No existe Beta ni canal Beta público.
- Full: licencia permanente de la versión comprada y 12 meses de mantenimiento correctivo desde la primera activación; HRP sigue funcionando al vencer el mantenimiento.
- Sin internet HRP abre y procesa. Fallos de backend, Feedback o Update Manager no bloquean el RIP.
- Ningún dato sale del equipo sin autorización explícita. No transmitir PDF, separaciones, nombres de trabajos ni rutas privadas.
- Updates: instaladores completos, SHA-256 y firma Ed25519; clave privada nunca en cliente ni repositorio. No se instalan automáticamente.
- Primera versión pública: **1.0** (formato técnico `1.0.0`).
- D-013: conservar y documentar los dos fallos CSRF conocidos en esta fase.
- D-014: icono `.ico` y splash corresponden a Antigravity; su ausencia es pendiente de implementación.
- D-021: Lote 2.3 aceptado por el dueño **con reservas**; no equivale a aprobación absoluta.
- El detalle y estado formal de D-001 a D-021 están en `DECISIONES.md`. No cambiar decisiones abiertas por inferencia.

## 4. Estado actual

| Etapa / lote | Estado actual |
|---|---|
| Etapa 1 (Python) | Entregada. Prueba en Linux REPORTADA; cifra de resultados no disponible en el repositorio (PENDIENTE de confirmación). |
| Lote 2.1 | Hecho; aislamiento de pruebas Windows incluido en el parche acumulativo 2.3. |
| Lote 2.2 | Hecho según informe (REPORTADO). Falta definir/implementar instalación real de updates: D-017. |
| Lote 2.3 | **ACEPTADO CON RESERVAS** por D-021. Suite Windows completa anterior al último ajuste; después solo 9 pruebas específicas. Reservas abajo. |
| HRF v0.2 | Estabilización valorada como aceptable, pero no autoriza empaquetar ni distribuir. D-016 y limpieza del paquete siguen pendientes. |
| Lote 2.4 (PyInstaller) | Instrucción preparada; **NO AUTORIZADO**. |
| Lote 2.5 (instalador) | Pendiente; no autorizado. |

**Lote 2.3 — resultados y reservas:** suite completa Windows anterior al último ajuste: 695 aprobadas, 2 fallidas (CSRF, D-013), 4 omitidas y 628 subtests aprobados (REPORTADO). Tras el último ajuste: 9 pruebas específicas aprobadas (REPORTADO). No se ha repetido la suite completa después del ajuste (PENDIENTE). La diferencia entre recuentos de 699 y 701 no está aclarada. Estos datos no corresponden a la Etapa 1.

**Parche acumulativo 2.3:** `docs/evidencias/lote_2_3_vs_etapa1.patch (2)`, 11 archivos, 224 610 bytes, SHA blob `61702bf88f106af98a6d086c8814d9def2c9ddb7` (VERIFICADO contra evidencia del repositorio). Frente a la versión anterior, la última actualización solo cambió `startup_splash.py` y `tests/test_startup_splash.py` (VERIFICADO). No confundir el cambio final de dos archivos con el parche acumulativo de 11.

**HRF — clasificación de hallazgos:** 20 PS reales procesados por el dueño: VERIFICADO POR EL DUEÑO; 38 pruebas y prueba de PS infinito sin procesos residuales: REPORTADO por Antigravity; recorte por BoundingBox desplazado: VERIFICADO mediante prueba real; comparación Python/EXE, eliminación de `pythonhrf.py` y copia de `HRF.rar`: PENDIENTE. D-016 sigue abierta.

## 5. Decisiones abiertas

- **D-015:** clave secreta fija de Flask (`app.py`).
- **D-016:** corregir BoundingBox desplazado en HRF o documentar la limitación antes de empaquetar.
- **D-017:** definir cómo se instala una actualización; `/api/hrp/updates/install` no existe.
- **D-018:** incluir Ghostscript o detectarlo; revisar implicaciones AGPL.
- **D-019:** unificar textos «Demo» por «Trial».
- **D-020:** Authenticode, claves de publicación y hosting del backend.

Solo el dueño puede cerrar estas decisiones. D-013 y D-014 están decididas, no abiertas.

## 6. Reglas de trabajo y distribución

- No introducir Beta. Quitar «Beta» de nombres, títulos, ejecutables e instalador. Versión/build deben venir de `BUILD_INFO.json`, sin fallbacks hardcodeados.
- El desinstalador no elimina `%APPDATA%\\HalftoneRIPPro`, `%LOCALAPPDATA%\\HalftoneRIPPro` ni `HKCU\\Software\\HalftoneRIPPro`.
- No telemetría ni envíos silenciosos. Fallos de servicios auxiliares no bloquean el RIP.
- Toda entrega técnica incluye ZIP, parche contra base exacta, lista de archivos modificados y resultados reales de pruebas.
- Cada etapa demuestra su objetivo antes de autorizar la siguiente. No iniciar 2.4/2.5 sin autorización expresa.

## 7. Aceptación de rendimiento — PENDIENTE DE EJECUCIÓN

Criterio común: el EXE no debe tardar más de un 20 % que Python en condiciones equivalentes. No hay resultados de esta comparación; el criterio no está cumplido hasta ejecutar y documentar las pruebas.

- **HRF:** mismo equipo y corpus de 20 archivos `.ps` reales; comparar Python, EXE portable y EXE instalado.
- **HRP:** mismo equipo y corpus representativo de trabajos reales, con `.ps` y PDF/X-4 y variedad de cantidades de colores; comparar Python, EXE portable y EXE instalado. No usar solo PS como sustituto de la cobertura PDF/X-4.
- **Ambos:** registrar arranque, tiempos individuales y totales, CPU/RAM; verificar PDFs resultantes; ejecutar trabajos consecutivos; probar cancelación y timeout; repetir tras instalación limpia y comprobar equipo sin Python instalado.

Referencia histórica de HRP, no comparable Python/EXE: 9 colores en 4 min 7 s en i5-3570 con 8 GB. El cuello de botella observado fue el disco.

## 8. Mantenimiento documental

- `DECISIONES.md`: decisiones acumulativas; no borrar ni reescribir entradas. Un cambio crea nueva decisión que referencia la anterior.
- `AVANCES.md`: cronología resumida, más reciente primero, con estado y certeza explícitos.
- Este plan es el resumen operativo; no duplicar aquí informes extensos. El historial largo va en `docs/historial/` (directorio aún no creado; por ahora permanece en `AVANCES.md`). Evidencias en `docs/evidencias/`, no en `node_modules/`.
