/* Barra de desplazamiento propia que flota sobre la página.
   La barra nativa ocupa una franja fija a la derecha y deja un hueco junto a las
   secciones de fondo oscuro; esta no ocupa espacio. Solo se usa con ratón
   (en móvil y tableta se mantiene la del sistema). Sin JavaScript se ve la
   barra nativa con estilo propio (css/base.css). */
(() => {
  const media = window.matchMedia("(hover: hover) and (pointer: fine)");
  const root = document.documentElement;
  let bar = null;
  let thumb = null;
  let frame = 0;
  let idleTimer = 0;
  let drag = null;
  let observer = null;

  const metrics = () => {
    const viewport = window.innerHeight;
    const total = root.scrollHeight;
    const size = Math.max(48, Math.round((viewport / total) * viewport));
    return { viewport, total, size, travel: viewport - size, range: total - viewport };
  };

  function update() {
    frame = 0;
    const { size, travel, range } = metrics();
    bar.classList.toggle("is-hidden", range <= 1);
    if (range <= 1) return;
    thumb.style.height = `${size}px`;
    thumb.style.transform = `translateY(${(window.scrollY / range) * travel}px)`;
  }

  const schedule = () => {
    if (!frame) frame = requestAnimationFrame(update);
  };

  function onScroll() {
    schedule();
    bar.classList.add("is-active");
    clearTimeout(idleTimer);
    idleTimer = setTimeout(() => bar.classList.remove("is-active"), 900);
  }

  const jump = (top, smooth) => window.scrollTo({ top, behavior: smooth ? "smooth" : "instant" });

  function onPointerDown(event) {
    if (event.button !== 0) return;
    event.preventDefault();
    const { size, travel, range } = metrics();
    if (event.target === thumb) {
      drag = { startY: event.clientY, startScroll: window.scrollY, ratio: range / travel };
      try {
        thumb.setPointerCapture(event.pointerId);
      } catch {}
      bar.classList.add("is-dragging");
      root.classList.add("is-scroll-dragging");
    } else {
      // Clic en el carril: lleva el centro de la barra hasta ese punto.
      jump(((event.clientY - size / 2) / travel) * range, true);
    }
  }

  function onPointerMove(event) {
    if (!drag) return;
    jump(drag.startScroll + (event.clientY - drag.startY) * drag.ratio, false);
  }

  function onPointerUp() {
    if (!drag) return;
    drag = null;
    bar.classList.remove("is-dragging");
    root.classList.remove("is-scroll-dragging");
  }

  function enable() {
    if (bar) return;
    bar = document.createElement("div");
    bar.className = "page-scrollbar";
    bar.setAttribute("aria-hidden", "true");
    thumb = document.createElement("div");
    thumb.className = "page-scrollbar-thumb";
    bar.appendChild(thumb);
    document.body.appendChild(bar);
    root.classList.add("has-page-scrollbar");

    bar.addEventListener("pointerdown", onPointerDown);
    thumb.addEventListener("pointermove", onPointerMove);
    thumb.addEventListener("pointerup", onPointerUp);
    thumb.addEventListener("pointercancel", onPointerUp);
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", schedule);
    // La altura cambia al cargar imágenes, animaciones o abrir preguntas frecuentes.
    observer = new ResizeObserver(schedule);
    observer.observe(document.body);
    update();
  }

  function disable() {
    if (!bar) return;
    window.removeEventListener("scroll", onScroll);
    window.removeEventListener("resize", schedule);
    observer.disconnect();
    bar.remove();
    bar = thumb = null;
    root.classList.remove("has-page-scrollbar");
  }

  const sync = () => (media.matches ? enable() : disable());
  media.addEventListener("change", sync);
  sync();
})();
