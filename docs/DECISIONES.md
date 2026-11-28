# HRP — Registro de decisiones

Solo se añaden entradas; no se borran ni se reescriben. Si una decisión cambia, se añade una nueva que la reemplaza y se anota el ID anterior.
Estados: **DECIDIDA**, **ABIERTA**, **REEMPLAZADA**.

| ID | Fecha | Decisión | Motivo | Estado |
|---|---|---|---|---|
| D-001 | 2026-11 | HRP es un solo producto con Trial de 30 días y Full de US$30 (pago único). No existe versión Beta ni canal Beta público; la licencia y el canal de distribución no se mezclan. | Es el modelo comercial real; "Beta" daba una imagen de producto incompleto. | DECIDIDA |
| D-002 | 2026-11 | Full: licencia permanente de la versión comprada y 12 meses de mantenimiento correctivo desde la activación. Los parches publicados en ese período siguen disponibles; los publicados después no. Sin promesa de funciones nuevas ni actualizaciones mayores ilimitadas. HRP sigue funcionando al vencer el mantenimiento. | Reglas comerciales confirmadas por el dueño. | DECIDIDA |
| D-003 | 2026-11 | Trial activo recibe actualizaciones; Trial vencido no. Los trabajos y archivos del usuario se protegen aunque expire el Trial. | Reglas comerciales confirmadas. | DECIDIDA |
| D-004 | 2026-11 | Sin internet HRP abre y procesa. Si falla el backend, Feedback o las actualizaciones, el motor RIP no se bloquea. | Funcionamiento local obligatorio. | DECIDIDA |
| D-005 | 2026-11 | Ningún dato, log o reporte sale del equipo sin autorización explícita del usuario. Nunca se transmiten PDF, separaciones, nombres de trabajos ni rutas. | Privacidad. | DECIDIDA |
| D-006 | 2026-11 | Actualizaciones con instaladores completos (no parches incrementales), verificación SHA-256 y firma Ed25519. La clave privada nunca va en el cliente ni en el repositorio. | Seguridad de la cadena de actualización. | DECIDIDA |
| D-007 | 2026-11 | Encuesta de opinión cada 15 días de uso. | Decisión comercial. La métrica de "día de uso" está documentada en la Etapa 1. | DECIDIDA |
| D-008 | 2026-11 | Reparto: Claude trabaja el código Python con ZIP; Antigravity el ejecutable, splash, ícono, PyInstaller, instalador, accesos directos y desinstalador. | Optimizar el uso de tokens y capacidades. | DECIDIDA |
| D-009 | 2026-11 | Cada etapa debe demostrar su objetivo antes de autorizar la siguiente. | Evitar perder el rumbo. | DECIDIDA |
| D-010 | 2026-11-28 | La primera versión pública que se instalará es la **1.0** (formato técnico `1.0.0`; el cliente rechaza "1.0" sin tercer componente). `0.4.17` queda como historial interno. | Sin Beta, 0.x suena a producto inacabado. | DECIDIDA |
| D-011 | 2026-11-28 | Antes del Lote 2.4 se estabiliza HRF como aplicación independiente (gratuita, sin activación ni internet), para incorporarlo como componente opcional al instalador de HRP 1.0. | HRF y HRP irán de la mano. | DECIDIDA |
| D-012 | 2026-11-28 | HRF acepta solo archivos `.ps` (se quita el soporte de `.eps`). HRP acepta `.ps` y PDF/X-4. | En serigrafía los archivos de separación de color deben ser `.ps`. | DECIDIDA |
| D-013 | 2026-11-28 | Los 2 tests CSRF fallidos conocidos se conservan y se documentan; no se corrigen dentro de esta fase. | Regla de no corregir lo ajeno al alcance. | DECIDIDA (confirmar si cambia) |
| D-014 | 2026-11-28 | El ícono `.ico` y el splash son responsabilidad de Antigravity. Hoy no existe `.ico` en el proyecto. | Reparto de etapas. | DECIDIDA / tarea pendiente (Lote 2.4) |
| D-015 | abierta | Cambiar la clave secreta fija de Flask (`app.py`) por una aleatoria por arranque. | Buena práctica; riesgo práctico bajo hoy (no hay sesiones). | **ABIERTA** |
| D-016 | abierta | Corregir el desplazamiento de BoundingBox en HRF antes de empaquetar, o documentarlo como limitación. | Prueba real: el contenido se recorta si el origen no es `0 0`. | **ABIERTA** |
| D-017 | abierta | Dónde y cómo se ejecuta la instalación de una actualización (el endpoint `/api/hrp/updates/install` no existe). Propuesta: la lanza `desktop_app.py` con hash verificado, respaldo previo y sin trabajo activo. | Hueco de diseño de la Etapa 1. | **ABIERTA** |
| D-018 | abierta | Ghostscript: incluirlo en el instalador o solo detectarlo (licencia AGPL, consultar con quien corresponda). | Implicaciones legales y de distribución. | **ABIERTA** |
| D-019 | abierta | Unificar el término "Demo" por "Trial" en la interfaz. | Coherencia comercial. | **ABIERTA** |
| D-020 | abierta | Firma Authenticode, claves de publicación y hosting del backend. | Fuera de la fase actual. | **ABIERTA** |
