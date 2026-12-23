# Tiles de inspección One Love

Los mosaicos alimentan la lupa de inspección a resolución original. No se generan desde los WebP.

## Generar localmente

Desde la raíz del repositorio:

```bash
python -m pip install Pillow
python scripts/build_one_love_assets.py
```

El script lee los seis PNG maestros de `originales/`, crea previews WebP de hasta 1400 px en `preview/` y genera tiles PNG de 1024 × 1024 (los bordes pueden ser menores) en una carpeta por placa. El nivel de tiles conserva los píxeles fuente sin remuestreo.

Después de ejecutar el script, sube los archivos generados de `preview/` y `tiles/` a la rama `web/zivah-site-revision`. El generador también crea `tiles/manifest.json`.

## Convención de nombres

Cada tile usa `x_y.png`, con coordenadas de columna y fila empezando en cero. La lupa solicita únicamente los tiles que cubren el área visible y las placas que están activas.

No muevas ni sobrescribas los TIFF/PNG de `originales/`.
