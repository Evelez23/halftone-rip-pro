# HRP — Previsualización y archivos de producción

**Estado:** descripción técnica basada en la auditoría de código comunicada el 2026-12-06 y en los hallazgos registrados el 2026-12-07.  
**Alcance:** distinguir las representaciones destinadas a pantalla de los archivos que el cliente descarga y utiliza como resultados de producción.  
**Nota de certeza:** los detalles de implementación aquí descritos proceden de la inspección técnica reportada; no sustituyen una nueva ejecución de pruebas sobre cada compilación.

## 1. Principio fundamental

HRP genera una separación rasterizada maestra para producción. Las imágenes que aparecen en la interfaz son representaciones derivadas para visualización. No deben confundirse con archivos de producción ni utilizarse para juzgar por sí solas la fidelidad de puntos finos.

La ruta auditada no genera dos tramas independientes (una para pantalla y otra para producción): la previsualización deriva del mismo TIFF maestro que se utiliza en las descargas.

## 2. Archivo maestro de producción

- El flujo de procesamiento rasteriza cada separación a la resolución y los DPI del trabajo.
- El resultado maestro es un TIFF por placa/separación, binario de 1 bit cuando corresponde.
- El TIFF se guarda con compresión LZW sin pérdida.
- Los TIFF maestros se incluyen en el ZIP de separaciones descargable.
- La generación del PDF conserva las separaciones en 1 bit y sus DPI; no es una captura de la previsualización de pantalla.
- El ZIP con ficha técnica agrega la ficha HTML al paquete de separaciones; no convierte la previsualización PNG en archivo de producción.

**Importante:** cuando se habla de conservar la trama, se hace referencia a los datos rasterizados de la separación maestra y a su resolución/DPI de trabajo, no a que la representación visual del navegador tenga idéntica apariencia en cada pantalla.

## 3. Representaciones para pantalla

### 3.1 Miniaturas y tarjetas de separaciones

- La función `smart_thumbnail` genera una miniatura de hasta 800 px de lado máximo.
- La miniatura se convierte a escala de grises de 8 bits, se reduce y se entrega como PNG para la interfaz.
- Esta representación es deliberadamente reducida y no sirve para inspeccionar la geometría real de cada punto de una trama fina.

### 3.2 Vista individual y vista compuesta

- El endpoint `/api/sep_image` abre el TIFF maestro y lo convierte al vuelo a PNG de 8 bits para que el navegador pueda mostrarlo.
- La conversión para visualización no crea un nuevo archivo maestro ni una exportación PNG de producción.
- La vista compuesta utiliza un canvas con límite de 1200 px; las vistas Física y Pixel también pueden reescalar la imagen para ajustarla a pantalla.
- La apariencia final puede verse afectada por el reescalado, la interpolación del navegador/canvas, la escala de pantalla, la composición de capas y los colores/opacidades elegidos para visualizar las separaciones.

## 4. Simulación visual

La simulación de impresión y los ajustes de presentación del composite (por ejemplo, color, opacidad, orden y modos de composición) afectan a la representación en pantalla. Por sí solos no modifican los TIFF maestros ni los archivos descargables.

Si una compensación debe formar parte del resultado de producción, debe aplicarse mediante el flujo de compensación correspondiente y volver a procesar el trabajo. Una simulación visual no equivale a aplicar esa compensación al raster de producción.

## 5. Consecuencia para la inspección de tramas finas

En LPI alto, los puntos pueden verse distintos, suavizados o formar patrones aparentes al reducir o reescalar la imagen para pantalla. Eso no demuestra por sí mismo que el TIFF maestro tenga una trama incorrecta.

Para revisar el resultado de producción deben inspeccionarse los archivos descargados (TIFF o PDF) con una herramienta que permita examinar su resolución y sus píxeles de forma adecuada. La vista previa es una ayuda de navegación y composición, no una prueba de fidelidad de punto a escala 1:1.

## 6. Corrección de la nota de interfaz (T1)

La interfaz contenía una afirmación incorrecta: «El archivo PNG exportado conserva la trama exacta a resolución completa». La auditoría confirmó que no existe una función de descarga/exportación PNG de separaciones.

El PNG de `/api/sep_image` se sirve para visualización (`as_attachment=False)); el nombre de archivo indicado en la respuesta no lo convierte en una descarga. Los resultados descargables son los TIFF y PDF.

Texto corregido propuesto:

**ES**
> La vista previa es una imagen reducida en pantalla: a tramas finas (LPI alto) puede mostrar un patrón ligeramente distinto al real por el reescalado. Los archivos descargables (TIFF y PDF) conservan la trama exacta a resolución completa.

**EN**
> The preview is a reduced on-screen image: at fine screens (high LPI) it may show a slightly different pattern due to rescaling. The downloadable files (TIFF and PDF) retain the exact screen at full resolution.

El diff de `es.js`, `en.js` e `index.html` fue compartido el 2026-12-07. La verificación visual de la interfaz en ambos idiomas queda pendiente hasta recibir evidencia de pantalla.

## 7. Límites y cautelas

- Los límites de 800 px y 1200 px se observaron en el código; no se encontró documentación que establezca por qué se eligieron exactamente esos valores.
- La previsualización puede diferir visualmente por reescalado, pero no se encontró evidencia de un segundo rasterizado independiente a menor DPI.
- Esta descripción no afirma que todos los visores PDF/TIFF representen los puntos de forma idéntica; la visualización depende también de la aplicación y del nivel de zoom.
- No se debe describir el PNG interno de previsualización como «PNG exportado» o como formato descargable de separaciones.
- Esta nota documenta la arquitectura observada. Cualquier cambio futuro en el pipeline de rasterización, previsualización o exportación debe actualizarla.

## 8. Componentes y rutas relevantes auditados

- `/api/process`: procesamiento y generación de separaciones.
- `smart_thumbnail`: miniaturas reducidas.
- `/api/sep_image`: conversión TIFF → PNG para visualización.
- `/api/download/`: descarga de resultados de producción.
- `/api/download_zip_with_spec`: ZIP de separaciones con ficha HTML.
- `generate_pdf`: generación del PDF de salida.
- `preview.js` y `PrintSimulation.js`: composición y simulación visual en pantalla.

**Separación de responsabilidades:** el TIFF maestro es la referencia rasterizada de producción; PNG/canvas son recursos de visualización; TIFF/PDF son las salidas descargables.
