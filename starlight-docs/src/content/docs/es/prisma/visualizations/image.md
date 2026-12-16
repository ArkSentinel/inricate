---
title: Imagen
description: Referencia del visual de cromo estático Imagen (VisualKind::Image) en Prisma V1.0, cubriendo activos locales PNG/JPEG, límites de bytes y píxeles (8 MiB, 8192 px, 32M píxeles) y texto alternativo.
sidebar:
  label: Imagen
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::Image` |
| Nombre en formato | `image` |
| Categoría | Cromo estático |
| `is_categorical` | `false` |
| `is_queryable` | `false` |
| `is_static` | `true` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Imagen** muestra un gráfico local PNG o JPEG (como un logotipo o diagrama) copiado dentro del contenedor del proyecto bajo `assets/`. Las URLs remotas HTTP/HTTPS y las rutas con salto de directorio nunca se aceptan, manteniendo los informes autocontenidos y seguros sin conexión.

## Datos requeridos y campos admitidos

- **Dimensiones:** Debe tener **0** dimensiones (`Visual::set_dimension` rechaza cualquier dimensión).
- **Medidas:** Debe tener **0** medidas (`Visual::set_measures` rechaza cualquier medida).
- **Especificación de cromo (`ChromeSpec::Image(ImageSpec)`):** Requerida mediante `Visual::set_chrome`.
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `chrome.is_some()`.

## Configuración y formato

- **Campos de `ImageSpec` (`bi-domain/src/chrome.rs`):**
  - `asset`: ruta relativa dentro de `IMAGE_ASSET_DIR` (`"assets/<archivo>"`), validada por `validate_asset_path` (sin barras invertidas, sin `..`, sin rutas absolutas ni URLs).
  - `width`, `height`: dimensiones declaradas en píxeles de la imagen.
  - `byte_len`: tamaño admitido en bytes del activo.
  - `alt`: texto alternativo opcional para VoiceOver y marcadores de posición, limitado a `MAX_CONTROL_LABEL_CHARS = 120` y sin caracteres de control.
- **Formatos admitidos:** Únicamente **PNG** y **JPEG** (`ImageError::UnsupportedFormat` para otros formatos).
- **Manejo de activo ausente (`draw_image`):** Cuando `ChromeContext::image_available` es `false`, `shape_chrome` dibuja un marcador de posición con líneas cruzadas y el texto `"Image unavailable"` en lugar de hacer fallar el renderizado de la página.
- **Nota sobre idioma y `Measure.format`:** `Image` es cromo estático (`is_queryable() == false`) y no realiza formateo numérico.
- **Capas analíticas:** No admitidas.

## Interacciones

- **`CrossFilter` / `CrossHighlight` / `None`:** Las imágenes estáticas no emiten `CrossSelection` ni reciben filtros cruzados o de segmentadores.
- **Drill-down y marcadores:** No admite `DrillHierarchy`. Puede mostrarse u ocultarse por `Bookmark` mediante `Page::hidden_visuals`.

## Filtros, restricciones y límites

Todos los límites de activos se aplican al importar y construir (`ImageSpec::new`):

- **Códecs admitidos:** Solo `PNG` y `JPEG`.
- **`MAX_IMAGE_BYTES = 8 MiB` (`8 * 1024 * 1024` bytes):** Tamaño máximo de archivo (`ImageError::TooLarge`).
- **`MAX_IMAGE_DIMENSION = 8_192` píxeles:** Ancho o alto máximo por eje (`ImageError::Dimensions`).
- **`MAX_IMAGE_PIXELS = 32M` (`32 * 1024 * 1024` píxeles):** Área total máxima `width * height` (`ImageError::Dimensions`).
- **`MAX_CONTROL_LABEL_CHARS = 120`:** Longitud máxima del texto `alt`.
- **Límites geométricos:** Tamaño mínimo del visual `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "img-brand-logo",
  "kind": "image",
  "title": "",
  "rect": { "x": 24, "y": 16, "width": 160, "height": 48 },
  "chrome": {
    "kind": "image",
    "asset": "assets/company-logo.png",
    "width": 640,
    "height": 192,
    "byte_len": 24576,
    "alt": "Logotipo corporativo"
  }
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| `ImageError::InvalidAssetPath` | La ruta apunta fuera de `assets/`, usa `\`, `..` o una URL `https://` | Copie el archivo local dentro de `assets/` del proyecto usando una ruta relativa como `assets/logo.png` |
| `ImageError::Dimensions` en una imagen `8000 x 8000` | El área total (`64M` píxeles) supera `MAX_IMAGE_PIXELS` (`32M`) aunque cada eje sea `<= 8192` | Reduzca la resolución para que `width * height <= 33,554,432` píxeles |
| Se muestra `"Image unavailable"` | Falta el archivo referenciado en el contenedor del proyecto | Vuelva a importar el activo de imagen en el proyecto |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Forma](../shape/)
- [Texto](../text/)
