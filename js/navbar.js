/**
 * Navbar: menú móvil, estado al hacer scroll, barra de progreso de lectura
 * y enlace activo según la página (atributo data-page del <body>).
 */
(() => {
  const navbar = document.getElementById("navbar");
  const toggle = document.getElementById("navbar-toggle");
  const menu = document.getElementById("navbar-menu");
  const mobileBreakpoint = window.matchMedia("(max-width: 991px)");

  if (!navbar || !toggle || !menu) {
    return;
  }

  /* ---------- Menú móvil ---------- */

  const isMenuOpen = () => toggle.getAttribute("aria-expanded") === "true";

  function setMenuState(isOpen) {
    menu.classList.toggle("active", isOpen);
    toggle.setAttribute("aria-expanded", String(isOpen));
    toggle.setAttribute("aria-label", isOpen ? "Cerrar menú" : "Abrir menú");
    document.body.classList.toggle("menu-open", isOpen && mobileBreakpoint.matches);
  }

  toggle.addEventListener("click", () => setMenuState(!isMenuOpen()));

  menu.addEventListener("click", (event) => {
    if (event.target.closest("a")) {
      setMenuState(false);
    }
  });

  document.addEventListener("click", (event) => {
    if (isMenuOpen() && !event.target.closest(".navbar")) {
      setMenuState(false);
    }
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && isMenuOpen()) {
      setMenuState(false);
      toggle.focus();
    }
  });

  mobileBreakpoint.addEventListener("change", () => setMenuState(false));

  /* ---------- Enlace activo según la página ---------- */

  const linksTrack = menu.querySelector(".navbar-links");
  const currentPage = document.body.dataset.page;
  const activeLink = currentPage ? menu.querySelector(`.navbar-link[data-nav="${currentPage}"]`) : null;

  if (activeLink) {
    activeLink.classList.add("active");
    activeLink.setAttribute("aria-current", "page");
  }

  // Coloca el indicador blanco bajo el enlace activo (solo escritorio).
  function moveIndicator() {
    if (!linksTrack || !activeLink || mobileBreakpoint.matches) {
      return;
    }

    linksTrack.style.setProperty("--indicator-x", `${activeLink.offsetLeft}px`);
    linksTrack.style.setProperty("--indicator-w", `${activeLink.offsetWidth}px`);
  }

  // Espera a las fuentes para medir bien el ancho, y luego activa la transición.
  const placeIndicator = () => {
    moveIndicator();
    requestAnimationFrame(() => linksTrack?.classList.add("is-ready"));
  };

  if (document.fonts?.ready) {
    document.fonts.ready.then(placeIndicator);
  } else {
    placeIndicator();
  }

  window.addEventListener("resize", moveIndicator, { passive: true });
  mobileBreakpoint.addEventListener("change", moveIndicator);

  /* ---------- Scroll: navbar compacta y progreso de lectura ---------- */

  let ticking = false;

  function updateOnScroll() {
    navbar.classList.toggle("is-scrolled", window.scrollY > 24);

    const scrollable = document.documentElement.scrollHeight - window.innerHeight;
    const progress = scrollable > 0 ? Math.min(window.scrollY / scrollable, 1) : 0;
    navbar.style.setProperty("--progress", progress.toFixed(4));

    ticking = false;
  }

  function requestUpdate() {
    if (!ticking) {
      ticking = true;
      window.requestAnimationFrame(updateOnScroll);
    }
  }

  window.addEventListener("scroll", requestUpdate, { passive: true });
  window.addEventListener("resize", requestUpdate, { passive: true });
  updateOnScroll();
})();
