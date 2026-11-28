# HRP — Plan maestro (fuente de verdad)

**Última actualización:** 2026-11-28 · **Responsable del proyecto:** dueño de HRP
**Regla:** este documento es lo primero que se lee en cualquier sesión (Claude, Antigravity, ChatGPT o el dueño). Si algo contradice lo que dice una conversación, **manda este documento**. Si este documento está desactualizado, se corrige aquí antes de seguir.

## Bloque de arranque (pegar al inicio de cada sesión nueva)

```
Trabajas en Halftone RIP Pro (HRP) 1.0. Antes de actuar lee docs/00_PLAN_MAESTRO.md,
docs/DECISIONES.md y las últimas entradas de docs/AVANCES.md del repositorio.
No decidas por tu cuenta nada marcado como ABIERTO. No modifiques nada fuera del alcance
del lote autorizado. Antes de ejecutar, dime en una línea qué entendiste y cualquier objeción.
Etiqueta cada resultado: probado y aprobado / fallido / no ejecutado / simulado. Detente al terminar.
```

## 1. Qué es HRP

- **Halftone RIP Pro (HRP):** aplicación de escritorio para Windows que separa colores y genera semitonos para talleres de serigrafía pequeños y medianos. Flask local dentro de PyWebView; funciona sin conexión. Datos del usuario en `%APPDATA%\HalftoneRIPPro` (anclas del Trial también en `%LOCALAPPDATA%\HalftoneRIPPro` y `HKCU\Software\HalftoneRIPPro`).
- **Halftone RIP Fast (HRF):** utilidad gratuita e independiente (.ps a PDF con Ghostscript). Sin activación, sin Trial, sin internet. Se ofrecerá como componente opcional del instalador de HRP.
- **Entradas:** HRP carga `.ps` y PDF/X-4. HRF carga solo `.ps`. Ninguno carga `.eps`.

## 2. Quién hace qué

| Responsable | Alcance |
|---|---|
| **Claude** | Código Python y pruebas. Solo trabaja con ZIP que le comparte el dueño. Etapa 1 (licencias, Trial, Feedback, Crash Reporter, backend, Update Manager). Revisión y auditoría. |
| **Antigravity** | Todo lo de Windows y el ejecutable: interfaz de integración, splash, PyInstaller, ícono `.ico`, instalador Inno Setup, accesos directos, desinstalador, prueba de instalación limpia. Ejecuta literalmente: hay que pedirle expresamente que objete y que informe con etiquetas. |
| **ChatGPT** | Planificación y revisión de apoyo. No es fuente de verdad. |
| **Dueño** | Decide, autoriza cada lote y aprueba cada cierre. |

## 3. Decisiones cerradas (detalle en DECISIONES.md)

- Un solo producto con dos estados de licencia: **Trial 30 días** y **Full US$30 (pago único)**. No existe versión ni canal Beta.
- Full: licencia permanente de la versión comprada, **12 meses de mantenimiento correctivo** desde la activación; sin promesa de funciones nuevas ni de actualizaciones mayores ilimitadas; HRP sigue funcionando al vencer el mantenimiento.
- Sin internet HRP abre y procesa. Ninguna falla de backend, Feedback o actualizaciones bloquea el motor RIP.
- Ningún dato sale del equipo sin autorización explícita del usuario.
- Actualizaciones: instaladores completos, verificación SHA-256 y firma Ed25519; la clave privada nunca va en el cliente ni en el repositorio.
- **Primera versión pública: 1.0 (técnicamente `1.0.0`).**
- Cada etapa demuestra su objetivo antes de autorizar la siguiente.

## 4. Estado actual

| Etapa / lote | Estado |
|---|---|
| Etapa 1 (Python) | Entregada. En Windows, suite completa: 695 pasadas, 2 fallidas conocidas (CSRF), 4 omitidas. |
| Lote 2.1 (aislamiento de pruebas en Windows) | Hecho (incluido en el parche 2.3). |
| Lote 2.2 (interfaz) | Hecho según informe. Hueco: falta el endpoint de instalación de actualizaciones. |
| Lote 2.3 (splash) | Completo y probado en WebView2 real. **Cierre formal pendiente de confirmar por el dueño.** |
| Etapa previa HRF (estabilización) | Aceptable. Abiertos: desplazamiento de BoundingBox, borrar `pythonhrf.py`. |
| Lote 2.4 (PyInstaller) | Instrucción preparada. **No autorizado todavía.** |
| Lote 2.5 (instalador) | Pendiente. |

## 5. Decisiones ABIERTAS (nadie las resuelve por su cuenta)

1. **Clave secreta fija de Flask** (`app.py`): cambiar a una aleatoria por arranque. Requiere autorización (toca `app.py`).
2. **HRF y BoundingBox desplazado:** corregir antes de empaquetar o documentar la limitación.
3. **Instalación de actualizaciones:** dónde se lanza (propuesta: `desktop_app.py`, con verificación del hash, respaldo previo y sin trabajo activo).
4. **Ghostscript:** ¿se incluye en el instalador o solo se detecta? (licencia AGPL; consultar).
5. **Los 2 tests CSRF:** regla vigente = conservar y documentar, no corregir.
6. **Textos "Demo" → "Trial"** en la interfaz.
7. **Firma Authenticode, claves de publicación y hosting del backend:** fuera de la fase actual.

## 6. Reglas fijas de trabajo

- Sin canal Beta; quitar "Beta" del nombre, título, ejecutable e instalador. Versión y build siempre desde `BUILD_INFO.json`; sin valores escritos a mano; subir el build en cada paquete.
- El desinstalador nunca borra `%APPDATA%\HalftoneRIPPro`, `%LOCALAPPDATA%\HalftoneRIPPro` ni `HKCU\Software\HalftoneRIPPro`.
- Informes con etiquetas: **probado y aprobado / fallido / no ejecutado / simulado**.
- Rendimiento del ejecutable: no más de un 20 % por encima de Python en la misma máquina; con 9 colores la PC no debe quedar inoperable (referencia: 9 colores en 4 min 7 s en un i5-3570 de 8 GB).
- Cada entrega incluye ZIP, parche contra la base, lista exacta de archivos modificados y resultados reales de pruebas.

## 7. Cómo se mantiene este documento

- Al cerrar un lote o tomar una decisión: una entrada nueva en `AVANCES.md` o `DECISIONES.md` (nunca se borran, solo se añaden) y actualizar las secciones 3, 4 y 5 de este plan.
- Mantenerlo en **una o dos páginas**. El historial largo vive en `docs/historial/`.
- Las evidencias (capturas, parches) se guardan en `docs/evidencias/` (no en `node_modules/`).
