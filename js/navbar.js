/**
 * Navbar: menú móvil, estado al hacer scroll y enlace activo según la sección.
 */
(() => {
  const navbar = document.getElementById("navbar");
  const toggle = document.getElementById("navbar-toggle");
  const menu = document.getElementById("navbar-menu");
  const mobileBreakpoint = window.matchMedia("(max-width: 768px)");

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

  /* ---------- Scroll: estado de la navbar y enlace activo ---------- */

  const links = menu.querySelectorAll(".navbar-link");
  const linksTrack = menu.querySelector(".navbar-links");
  const sections = Array.from(links, (link) => document.querySelector(link.hash)).filter(Boolean);
  let activeId = "";
  let ticking = false;

  // Desplaza el indicador blanco hasta el enlace activo (solo escritorio).
  function moveIndicator() {
    const active = menu.querySelector(".navbar-link.active");

    if (!linksTrack || !active || mobileBreakpoint.matches) {
      return;
    }

    linksTrack.style.setProperty("--indicator-x", `${active.offsetLeft}px`);
    linksTrack.style.setProperty("--indicator-w", `${active.offsetWidth}px`);
  }

  function setActiveLink(id) {
    if (id === activeId) {
      return;
    }

    activeId = id;
    links.forEach((link) => {
      const isActive = link.hash === `#${id}`;
      link.classList.toggle("active", isActive);
      link.toggleAttribute("aria-current", isActive);
    });
    moveIndicator();
  }

  // Activa la última sección enlazada cuyo inicio ya pasó el 45% de la pantalla.
  // Las secciones sin enlace (detalle de servicios) heredan la anterior.
  function updateOnScroll() {
    navbar.classList.toggle("is-scrolled", window.scrollY > 24);

    const scrollable = document.documentElement.scrollHeight - window.innerHeight;
    const progress = scrollable > 0 ? Math.min(window.scrollY / scrollable, 1) : 0;
    navbar.style.setProperty("--progress", progress.toFixed(4));

    const threshold = window.innerHeight * 0.45;
    let current = sections[0];

    for (const section of sections) {
      if (section.getBoundingClientRect().top <= threshold) {
        current = section;
      }
    }

    if (current) {
      setActiveLink(current.id);
    }

    ticking = false;
  }

  function requestUpdate() {
    if (!ticking) {
      ticking = true;
      window.requestAnimationFrame(updateOnScroll);
    }
  }

  window.addEventListener("scroll", requestUpdate, { passive: true });
  window.addEventListener("resize", () => {
    moveIndicator();
    requestUpdate();
  }, { passive: true });
  mobileBreakpoint.addEventListener("change", moveIndicator);
  updateOnScroll();

  // Coloca el indicador sin animación cuando ya cargaron las fuentes, y anima desde ahí.
  const placeIndicator = () => {
    moveIndicator();
    requestAnimationFrame(() => linksTrack?.classList.add("is-ready"));
  };

  if (document.fonts?.ready) {
    document.fonts.ready.then(placeIndicator);
  } else {
    placeIndicator();
  }
})();
