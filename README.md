# Bstudio — Sitio web de la agencia

Landing page de **Bstudio**, agencia de desarrollo web, software a medida y diseño gráfico.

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
│                              Proceso, Resultados y Contacto
│
├── js/
│   ├── vendor/
│   │   └── lottie-svg.min.js  Librería Lottie (renderizador SVG)
│   ├── intro.js               Animación de entrada del vídeo del hero
│   ├── navbar.js              Menú móvil, estado al hacer scroll, enlace activo
│   └── main.js                Reveal al hacer scroll, contadores y Lottie
│
├── assets/
│   ├── fonts/                 Poppins (300–600) y Space Grotesk (700)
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
| Detalle de servicios | `#web-title`, … | Lottie `feature-*.json`                        |
| Cómo trabajamos      | `#proceso`      | Aparición escalonada                           |
| Resultados           | `#resultados`   | Contadores de porcentaje                       |
| Contacto             | `#contacto`     | Anillo giratorio en CSS                        |

---

## Tareas habituales

### Añadir una animación Lottie

1. Copia el `.json` en `assets/lottie/`.
2. Crea un contenedor con el atributo `data-lottie`:

   ```html
   <div class="lottie-visual" data-lottie="assets/lottie/mi-animacion.json" aria-hidden="true"></div>
   ```

   Para el tamaño de icono pequeño, usa la clase `lottie-icon`.

> Las 5 animaciones `feature-*` están editadas: el logo de la barra del navegador simulado es el de Bstudio (vectorizado con Space Grotesk). En `feature-support` se añadió como capa nueva con fundido de entrada. Si se vuelven a exportar desde el archivo original, habrá que repetir ese cambio.

No hace falta tocar el JavaScript: `main.js` detecta todos los `[data-lottie]`. Cada uno se descarga cuando está a menos de 400 px de la pantalla y se reproduce una vez al ser visible al 30 %.

### Hacer que un elemento aparezca al hacer scroll

Añádele la clase `reveal`. Si el contenedor de un grupo de tarjetas lleva la clase `stagger`, cada tarjeta aparece con un pequeño retraso respecto a la anterior.

### Añadir un contador

```html
<h3 class="result-number" data-count="75">0%</h3>
```

### Cambiar colores o fuentes

Todos están en las variables de `:root`, en `css/base.css`:

```css
--color-dark: #121c22;   /* fondo oscuro y textos */
--color-warm: #ffad40;   /* naranja de marca */
--color-cream: #f7f5ef;  /* fondo claro */
```

### Añadir un enlace a la navbar

Añade un `<a class="navbar-link" href="#id-seccion">` dentro de `#navbar-menu`. El enlace se marca como activo solo cuando la sección con ese `id` pasa por la mitad de la pantalla.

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
| Fuente Space Grotesk  | 81 KB   | 21 KB (WOFF, subconjunto latino)     |
| Fuentes Poppins       | 7       | 4 (solo los pesos que se usan)       |

### Regenerar los recursos optimizados

Si cambias el vídeo o la fuente, puedes volver a generarlos así:

```bash
# Vídeo (requiere ffmpeg)
ffmpeg -i original.mp4 -map 0:v:0 -c:v libx264 -preset slow -crf 25 \
  -pix_fmt yuv420p -movflags +faststart -an assets/video/hero.mp4
ffmpeg -ss 0.5 -i assets/video/hero.mp4 -frames:v 1 assets/video/hero-poster.webp

# Fuente (requiere fonttools: pip install fonttools)
pyftsubset SpaceGrotesk-Bold.otf --flavor=woff --layout-features='*' \
  --unicodes="U+0020-007E,U+00A0-00FF,U+2013-2014,U+2018-201D,U+2026,U+2190-2193,U+20AC" \
  --output-file=assets/fonts/space-grotesk-700.woff
```

---

## Pendiente

- [ ] Poner las URLs reales de Instagram, Facebook y LinkedIn en el footer (ahora apuntan a `#`).
- [ ] Confirmar el email de contacto (`hola@bstudio.com`).
- [ ] Decidir si se borra la carpeta `_archivo/`.
