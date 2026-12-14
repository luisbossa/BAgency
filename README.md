# Bstudio — Sitio web de la agencia

Landing page de **Bstudio**, estudio que diseña y desarrolla páginas web, tiendas online y software a medida. Los textos están pensados para vender: lenguaje sencillo para clientes sin conocimientos técnicos y detalles concretos para empresas.

Es un sitio estático hecho con HTML, CSS y JavaScript, sin frameworks ni proceso de compilación. Las ilustraciones animadas usan [Lottie](https://airbnb.io/lottie/) con el renderizador SVG.

---

## Cómo ejecutarlo

Las animaciones Lottie se cargan por `fetch`, así que **la página tiene que servirse desde un servidor local**. Si abres `index.html` con doble clic (`file://`), las animaciones no aparecen.

Usa cualquiera de estas opciones:

```bash
# Opción 1: extensión Live Server de VS Code (puerto 5501, ver .vscode/settings.json)
# Clic derecho en index.html → "Open with Live Server"

# Opción 2: Python
python -m http.server 5500

# Opción 3: Node
npx serve .
```

Después abre `http://localhost:5500` (o el puerto que indique la herramienta).

---

## Estructura del proyecto

```
agencia/
├── index.html                 Página única con todas las secciones
├── favicon.ico
├── README.md
│
├── css/
│   ├── base.css               Fuentes, variables, reset, botones, animación .reveal
│   ├── layout.css             Navbar, intro de vídeo + hero, footer
│   └── sections.css           Cinta, Sobre nosotros, Servicios, detalle,
│                              Proceso, Ventajas y Contacto
│
├── js/
│   ├── vendor/
│   │   └── lottie-svg.min.js  Librería Lottie (renderizador SVG)
│   ├── intro.js               Animación de entrada del vídeo del hero
│   ├── navbar.js              Menú móvil, estado al hacer scroll, enlace activo
│   └── main.js                Reveal al hacer scroll, contadores y Lottie
│
├── assets/
│   ├── fonts/                 Sora, Inter y JetBrains Mono (woff2, latín)
│   ├── icons/                 Iconos SVG de la interfaz
│   │   ├── process/           Iconos de la sección "Cómo trabajamos"
│   │   └── social/            Instagram, Facebook, LinkedIn
│   ├── images/                Imagen del bloque de contacto
│   ├── lottie/                Animaciones Lottie (.json)
│   └── video/                 Vídeo del hero y su imagen de portada
│
└── _archivo/                  Originales y archivos sin usar (no los carga la web)
```

### Orden de carga

Los cuatro scripts del `<head>` llevan `defer`, así que se ejecutan en este orden cuando el HTML ya está listo:

1. `vendor/lottie-svg.min.js`: tiene que cargarse antes que `main.js`.
2. `intro.js`
3. `navbar.js`
4. `main.js`

---

## Secciones de la página

| Sección              | Ancla           | Animación                                      |
| -------------------- | --------------- | ---------------------------------------------- |
| Hero                 | `#inicio`       | Vídeo que pasa de pantalla completa a su marco |
| Cinta de servicios   | —               | Desplazamiento infinito en CSS                 |
| Sobre Bstudio        | —               | Lottie `about.json`                            |
| Servicios (3)        | `#servicios`    | Lottie `service-*.json`                        |
| Detalle de servicios | ver abajo       | Lottie `feature-*.json`                        |
| Cómo trabajamos      | `#proceso`      | Aparición escalonada                           |
| Ventajas             | `#ventajas`     | Contadores animados                            |
| Contacto             | `#contacto`     | Anillo giratorio en CSS                        |

Anclas del detalle de servicios: `#web-title` (páginas web), `#tienda-title` (tiendas online), `#software-title` (software a medida), `#ux-title` (experiencia de usuario) y `#ui-title` (diseño e imagen).

---

## Tareas habituales

### Añadir una animación Lottie

1. Copia el `.json` en `assets/lottie/`.
2. Crea un contenedor con el atributo `data-lottie`:

   ```html
   <div class="lottie-visual" data-lottie="assets/lottie/mi-animacion.json" aria-hidden="true"></div>
   ```

   Para el tamaño de icono pequeño, usa la clase `lottie-icon`.

> Las 5 animaciones `feature-*` están editadas: el logo de la barra del navegador simulado es el de Bstudio (vectorizado con la fuente Sora). En `feature-support` se añadió como capa nueva con fundido de entrada. Si se vuelven a exportar desde el archivo original, habrá que repetir ese cambio.

No hace falta tocar el JavaScript: `main.js` detecta todos los `[data-lottie]`. Cada uno se descarga cuando está a menos de 400 px de la pantalla y se reproduce una vez al ser visible al 30 %.

### Hacer que un elemento aparezca al hacer scroll

Añádele la clase `reveal`. Si el contenedor de un grupo de tarjetas lleva la clase `stagger`, cada tarjeta aparece con un pequeño retraso respecto a la anterior.

### Destacar una palabra en un título

Envuelve la palabra en `<span class="mark">…</span>`. Si está dentro de un bloque `.reveal`, el subrayado de pincel verde menta se dibuja cuando el bloque aparece en pantalla. El trazo es un SVG dentro de `.mark` en `css/sections.css`.

### Añadir un contador

```html
<h3 class="result-number" data-count="75">0%</h3>
<h3 class="result-number" data-count="24" data-suffix="h">0h</h3>
```

`data-suffix` es opcional (por defecto `%`).

### Cambiar colores o fuentes

Las fuentes se definen con `@font-face` al principio de `css/base.css`:

| Variable         | Fuente         | Uso                                                 |
| ---------------- | -------------- | --------------------------------------------------- |
| `--font-display` | Sora           | Títulos, navbar, logo y cinta de servicios          |
| `--font-body`    | Inter          | Textos, botones y listas                            |
| `--font-mono`    | JetBrains Mono | Etiquetas pequeñas ("Paso 01", numeración "01")     |

Sora e Inter son fuentes variables: un único archivo cubre todos los pesos (Sora 600–700, Inter 400–600).

Los colores están en las variables de `:root`, en `css/base.css`:

```css
--color-dark: #0a1222;          /* azul marino: secciones oscuras y textos */
--color-primary: #2f6bff;       /* azul eléctrico de marca: botones, iconos, acentos */
--color-primary-deep: #1a4fe0;  /* azul oscuro: degradados y hover */
--color-primary-soft: #e8efff;  /* azul muy claro: fondo de Ventajas */
--color-accent: #14d9a4;        /* verde menta: detalles secundarios */
--color-bg: #f5f7fb;            /* fondo claro */
```

Las variables `--color-*-rgb` (por ejemplo `--color-primary-rgb: 47, 107, 255`) guardan el mismo color en formato `r, g, b` para usarlo con transparencia: `rgba(var(--color-primary-rgb), 0.3)`. Si cambias un color, actualiza también su versión `-rgb`.

Los colores que no dependen del CSS hay que cambiarlos aparte:

- **Iconos SVG** (`assets/icons/`): azul `#4F84FF` / `#2F6BFF` escrito dentro de cada archivo.
- **Animaciones Lottie** (`assets/lottie/`): los colores están dentro del JSON. Los tonos de marca están en azul eléctrico y los fondos oscuros en azul marino, conservando la luminosidad de cada tono original.
- **`<meta name="theme-color">`** en `index.html`.
- **Degradados de las tarjetas de Ventajas** (`.result-card` y `.result-inner` en `css/sections.css`).

### Cambiar el ancho y el espaciado

Todo sale de tres variables en `css/base.css`:

| Variable | Qué controla | Valores |
| --- | --- | --- |
| `--container-max` | Ancho máximo del contenido (`.main-container`); la navbar y el hero se calculan a partir de él | 1240px → 1360px (≥1280) → 1480px (≥1600) → 1600px (≥1920) |
| `--container-pad` | Margen lateral mínimo | 3rem → 4rem (≥1280); 2.25rem (≤991), 1.5rem (≤767), 1.25rem (≤479) |
| `--section-space` | Espacio vertical entre secciones | 8rem; 6rem (≤991), 4.5rem (≤767) |

### Añadir un enlace a la navbar

Añade un `<a class="navbar-link" href="#id-seccion"><span>Texto</span></a>` dentro de `.navbar-links` (en `#navbar-menu`). El indicador blanco se desliza solo hasta el enlace activo y la línea inferior de la navbar muestra el progreso de lectura; ambos los controla `js/navbar.js`. El enlace se marca como activo solo cuando la sección con ese `id` pasa por la mitad de la pantalla.

---

## Accesibilidad y rendimiento

- Con **prefers-reduced-motion** activo se omite la intro del vídeo, los Lottie se muestran en su último fotograma y las transiciones CSS se desactivan.
- Hay un enlace "Saltar al contenido", foco visible en botones y `aria-expanded` en el menú móvil.
- Los Lottie se cargan solo cuando se acercan a la pantalla, no todos al abrir la página.
- Recursos optimizados (los originales están en `_archivo/`):

| Recurso               | Antes   | Ahora                                |
| --------------------- | ------- | ------------------------------------ |
| Vídeo del hero        | 7,9 MB  | 1,4 MB (H.264, CRF 25, sin audio)    |
| Imagen de contacto    | 1,29 MB | 35 KB (WebP 1600 px)                 |
| Fuentes               | 8 archivos | 3 woff2 variables, solo latín (95 KB en total) |

### Regenerar los recursos optimizados

Si cambias el vídeo, puedes volver a generarlo así:

```bash
# Vídeo (requiere ffmpeg)
ffmpeg -i original.mp4 -map 0:v:0 -c:v libx264 -preset slow -crf 25 \
  -pix_fmt yuv420p -movflags +faststart -an assets/video/hero.mp4
ffmpeg -ss 0.5 -i assets/video/hero.mp4 -frames:v 1 assets/video/hero-poster.webp
```

---

## Pendiente

- [ ] Poner las URLs reales de Instagram, Facebook y LinkedIn en el footer (ahora apuntan a `#`).
- [ ] Decidir si se borra la carpeta `_archivo/`.
