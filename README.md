# Bstudio — Sitio web de la agencia

Sitio web de **Bstudio**, estudio que diseña y desarrolla páginas web, tiendas online y software a medida. Los textos están pensados para vender: lenguaje sencillo para clientes sin conocimientos técnicos y detalles concretos para empresas.

Es un sitio estático hecho con HTML, CSS y JavaScript, sin frameworks ni proceso de compilación. Las ilustraciones animadas usan [Lottie](https://airbnb.io/lottie/) con el renderizador SVG.

---

## Cómo ejecutarlo

Las animaciones Lottie se cargan por `fetch`, así que **el sitio tiene que servirse desde un servidor local**. Si abres un `.html` con doble clic (`file://`), las animaciones no aparecen.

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
├── index.html                 Inicio (landing con la intro de vídeo)
├── servicios.html             Los 4 servicios + guía "¿No sabes qué necesitas?"
├── paginas-web.html           ┐
├── tiendas-online.html        │ Una página por servicio: para quién es, qué
├── software-a-medida.html     │ incluye, cómo lo hacemos, preguntas frecuentes,
├── diseno-ux-ui.html          ┘ servicios relacionados y llamada a la acción
├── como-trabajamos.html       Proceso detallado, compromisos y preguntas frecuentes
├── nosotros.html              Equipo, valores y con quién trabajamos
├── contacto.html              Formulario de presupuesto
├── privacidad.html            Política de privacidad
├── 404.html                   Página de error (configúrala en tu hosting)
├── favicon.ico
├── README.md
│
├── css/
│   ├── base.css               Fuentes, variables, reset, botones, animación .reveal
│   ├── layout.css             Navbar, intro de vídeo + hero, footer
│   ├── sections.css           Secciones de la portada (también reutilizadas
│   │                          en las páginas interiores)
│   └── pages.css              Componentes de las páginas interiores
│
├── js/
│   ├── vendor/
│   │   └── lottie-svg.min.js  Librería Lottie (renderizador SVG)
│   ├── intro.js               Animación de entrada del vídeo del hero
│   ├── navbar.js              Menú móvil, estado al hacer scroll, enlace activo
│   ├── scrollbar.js           Barra de desplazamiento propia (solo con ratón)
│   ├── main.js                Reveal al hacer scroll, contadores y Lottie
│   ├── select.js              Desplegables personalizados (páginas con <select>)
│   └── contact.js             Formulario de presupuesto (solo en contacto.html)
│
├── scripts/
│   └── sincronizar-layout.py  Copia header y footer de index.html al resto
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

Los scripts del `<head>` llevan `defer`, así que se ejecutan en orden cuando el HTML ya está listo:

1. `vendor/lottie-svg.min.js`: solo en páginas con Lottie; tiene que ir antes que `main.js`.
2. `intro.js`: solo en `index.html`.
3. `navbar.js` y `scrollbar.js`: en todas las páginas. `scrollbar.js` cambia la barra nativa por una que flota sobre la página, para que no deje una franja clara junto a las secciones oscuras. Con pantallas táctiles se mantiene la barra del sistema.
4. `main.js`
5. `select.js` y después `contact.js`: solo en `contacto.html`.

---

## Recorrido pensado para captar clientes

Todas las páginas llevan al formulario de `contacto.html`, que es el objetivo del sitio:

- **Botón fijo "Pedir presupuesto"** en la navbar de todas las páginas, y un bloque final de contacto en cada una.
- **Servicio preseleccionado**: los botones de cada servicio enlazan a `contacto.html?servicio=web|tienda|software|diseno` (o `nose`), y el formulario llega con esa opción marcada.
- **Páginas de servicio** con la estructura que responde a las dudas típicas: situaciones con las que el cliente se identifica, qué incluye, cómo lo hacemos, preguntas frecuentes y servicios relacionados.
- **Guía "¿No sabes qué necesitas?"** en `servicios.html`: cada problema lleva al servicio que lo resuelve.
- **Garantías junto a los botones** ("Respuesta en menos de 24 h", "Presupuesto sin compromiso", "Sin tecnicismos") y un "¿Qué pasa después?" en el formulario para quitar dudas antes de enviarlo.
- **Migas de pan** en las páginas interiores y enlaces cruzados entre servicios.

### Formulario de presupuesto

`contacto.html` no necesita servidor. Al enviarlo, `js/contact.js` valida los campos y abre el correo del usuario con la solicitud ya redactada para `bstudio@gmail.com`.

Para recibir las solicitudes sin que el usuario salga de la página, crea un formulario en un servicio como [Formspree](https://formspree.io) y pon su URL en el atributo `data-endpoint` del `<form id="quote-form">`. Si ese servicio falla, el script vuelve a abrir el correo para que la solicitud no se pierda. El destinatario se cambia en `data-recipient`.

Los `<select>` se muestran como desplegables propios (`js/select.js`). Se manejan con ratón, táctil y teclado: flechas, Inicio/Fin, Enter, Esc y escribir la primera letra. El `<select>` real sigue dentro del formulario y se actualiza solo, así que el envío no cambia. Para usarlo en otra página, carga `js/select.js` en ella. Para dejar un select con el aspecto nativo, añádele `data-native`.

## Secciones de la portada

| Sección              | Ancla           | Animación                                      |
| -------------------- | --------------- | ---------------------------------------------- |
| Hero                 | `#inicio`       | Vídeo que pasa de pantalla completa a su marco |
| Cinta de servicios   | —               | Desplazamiento infinito en CSS                 |
| Sobre Bstudio        | —               | Lottie `about.json`                            |
| Servicios (3)        | `#servicios`    | Lottie `card-*.json` (escena de cada servicio) |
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

> `about.json` (sección de introducción) está editada: se quitaron los auriculares y la pantalla inclinada muestra la tienda online de un negocio ficticio ("nativa"). Esa imagen va incrustada en el JSON como WebP. Su fuente es `_archivo/lottie/about-mockup.html` (600 × 1096 px), que se renderiza y se deforma a la perspectiva de la página. El arco y la forma azul que flotaban al lado se cambiaron por dos tarjetas: «Tu proyecto» (etapas y avance) y «Resultados del mes» (+42 % clientes, −12 h de trabajo), que resumen el texto de la sección. Son capas de imagen (WebP) que conservan las animaciones de entrada originales, y su fuente es `_archivo/lottie/about-tarjetas.html` (se capturan a 2× con fondo transparente). El original está en `_archivo/lottie/about.original.json`.
>
> Las 5 animaciones `feature-*` se generan por código con `_archivo/lottie/generador/scenes.py`, que usa las fuentes y colores del sitio. Cada una muestra un ejemplo de su servicio: la web de un café, una tienda, un panel de gestión, una herramienta de diseño y un kit de marca. Las piezas aparecen una a una. Para cambiar textos, colores o tiempos, edita `scenes.py` y ejecútalo (`pip install fonttools brotli`). Las versiones anteriores están en `_archivo/lottie/servicios-anteriores/`. `feature-web-light` y `feature-software-light` son las versiones claras que usan `paginas-web.html` y `software-a-medida.html`, porque su fondo es claro.
>
> Las escenas de las tarjetas de servicios de la portada (`card-web`, `card-software`, `card-design`) salen de `_archivo/lottie/generador/service_cards.py`. Los `service-*.json` siguen usándose como iconos en `servicios.html`.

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
- **`<meta name="theme-color">`** en cada página.
- **Degradados de las tarjetas de Ventajas** (`.result-card` y `.result-inner` en `css/sections.css`).

### Cambiar el ancho y el espaciado

Todo sale de tres variables en `css/base.css`:

| Variable | Qué controla | Valores |
| --- | --- | --- |
| `--container-max` | Ancho máximo del contenido (`.main-container`); la navbar y el hero se calculan a partir de él | 1240px → 1360px (≥1280) → 1480px (≥1600) → 1600px (≥1920) |
| `--container-pad` | Margen lateral mínimo | 3rem → 4rem (≥1280); 2.25rem (≤991), 1.5rem (≤767), 1.25rem (≤479) |
| `--section-space` | Espacio vertical entre secciones | 8rem; 6rem (≤991), 4.5rem (≤767) |

### Cambiar la navbar o el footer

El header y el footer se repiten en todas las páginas. Para no editarlos diez veces:

1. Haz el cambio **solo en `index.html`**, entre los comentarios `<!-- layout:header -->` / `<!-- /layout:header -->` o `<!-- layout:footer -->` / `<!-- /layout:footer -->`.
2. Ejecuta `python scripts/sincronizar-layout.py` desde la raíz del proyecto.

Cada enlace de la navbar tiene un `data-nav`, y cada página indica su sección con `data-page` en el `<body>` (`inicio`, `servicios`, `proceso` o `nosotros`). `js/navbar.js` marca como activo el enlace que coincide y desliza el indicador blanco hasta él. La navbar pasa a menú desplegable por debajo de 992 px.

### El logo

El símbolo es una «b» geométrica (un trazo vertical y un anillo) en blanco sobre un cuadrado azul degradado, con un «píxel» menta arriba a la derecha. Es un SVG en línea dentro de `.logo-mark`, en el header y en el footer. Los estilos están en `css/base.css` (`.logo-mark`, `.logo-stem`, `.logo-ring`, `.logo-pixel`).

El mismo dibujo aparece en `favicon.ico` (16–256 px) y en el logo de las 5 animaciones `feature-*`, en el grupo «Mark b». Si cambias el símbolo, actualiza esos tres sitios. El favicon anterior está en `_archivo/images/favicon-original.ico`.

### Crear una página nueva

Copia una página interior parecida (por ejemplo `nosotros.html`), cambia el `<title>`, la `<meta name="description">`, el `data-page` del `<body>` y el contenido de `<main>`. Las piezas disponibles están en `css/pages.css`: cabecera con migas (`.page-hero`), tarjetas de situación (`.need-card`), pasos (`.steps`), preguntas frecuentes (`.faq-item` con `<details>`), servicios relacionados (`.related-card`), línea de tiempo (`.timeline`) y valores (`.value-card`).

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
- [ ] Conectar el formulario a un servicio de envío (`data-endpoint` en `contacto.html`).
- [ ] Revisar las respuestas de las preguntas frecuentes y la política de privacidad con lo que realmente ofrece Bstudio (plazos, métodos de pago, soporte, trabajo a distancia, tratamiento de datos).
- [ ] Configurar `404.html` como página de error en el hosting.
- [ ] Decidir si se borra la carpeta `_archivo/`.
