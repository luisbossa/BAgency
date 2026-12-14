const navbarToggle = document.getElementById("navbar-toggle");
const navbarMenu = document.getElementById("navbar-menu");
const mobileBreakpoint = window.matchMedia("(max-width: 768px)");
const introVideo = document.getElementById("intro-video");
const heroVideoFrame = document.querySelector(".hero-video-frame");

function setMenuState(isOpen) {
  navbarMenu.classList.toggle("active", isOpen);
  navbarToggle.setAttribute("aria-expanded", String(isOpen));
  navbarToggle.setAttribute(
    "aria-label",
    isOpen ? "Cerrar menu" : "Abrir menu",
  );
  document.body.classList.toggle(
    "menu-open",
    isOpen && mobileBreakpoint.matches,
  );
}

navbarToggle.addEventListener("click", () => {
  const isOpen = navbarToggle.getAttribute("aria-expanded") === "true";
  setMenuState(!isOpen);
});

document.querySelectorAll(".navbar-link, .navbar-cta").forEach((link) => {
  link.addEventListener("click", () => setMenuState(false));
});

document.addEventListener("keydown", (event) => {
  if (event.key === "Escape") {
    setMenuState(false);
  }
});

document.addEventListener("click", (event) => {
  const isOpen = navbarToggle.getAttribute("aria-expanded") === "true";
  const clickedInsideNav = event.target.closest(".navbar");

  if (isOpen && !clickedInsideNav) {
    setMenuState(false);
  }
});

mobileBreakpoint.addEventListener("change", () => setMenuState(false));

function finishIntro() {
  document.body.classList.remove("intro-loading");
  document.body.classList.add("intro-done");
}

function playHeroIntro() {
  if (!introVideo || !heroVideoFrame) {
    finishIntro();
    return;
  }

  const prefersReducedMotion = window.matchMedia(
    "(prefers-reduced-motion: reduce)",
  ).matches;

  if (prefersReducedMotion) {
    finishIntro();
    return;
  }

  window.scrollTo(0, 0);

  const targetRect = heroVideoFrame.getBoundingClientRect();
  const targetRadius = window.getComputedStyle(heroVideoFrame).borderRadius;

  introVideo.style.inset = "0 auto auto 0";
  introVideo.style.width = "100vw";
  introVideo.style.height = "100vh";
  introVideo.style.transition = "none";

  window.requestAnimationFrame(() => {
    window.requestAnimationFrame(() => {
      introVideo.style.transition =
        "top 1.05s cubic-bezier(0.76, 0, 0.24, 1), left 1.05s cubic-bezier(0.76, 0, 0.24, 1), width 1.05s cubic-bezier(0.76, 0, 0.24, 1), height 1.05s cubic-bezier(0.76, 0, 0.24, 1), border-radius 1.05s cubic-bezier(0.76, 0, 0.24, 1)";
      introVideo.style.top = `${targetRect.top}px`;
      introVideo.style.left = `${targetRect.left}px`;
      introVideo.style.width = `${targetRect.width}px`;
      introVideo.style.height = `${targetRect.height}px`;
      introVideo.style.borderRadius = targetRadius;
    });
  });

  let introFinished = false;

  function completeIntro() {
    if (introFinished) {
      return;
    }

    introFinished = true;
    introVideo.remove();
    finishIntro();
  }

  introVideo.addEventListener("transitionend", (event) => {
    if (event.propertyName === "width") {
      completeIntro();
    }
  });

  window.setTimeout(completeIntro, 1400);
}

window.addEventListener("load", playHeroIntro);

/* Estado de la navbar al hacer scroll */
const navbar = document.getElementById("navbar");

function updateNavbarState() {
  navbar.classList.toggle("is-scrolled", window.scrollY > 24);
}

updateNavbarState();
window.addEventListener("scroll", updateNavbarState, { passive: true });

/* Enlace activo segun la seccion visible */
const navLinks = document.querySelectorAll(".navbar-link");
const trackedSections = Array.from(navLinks)
  .map((link) => document.querySelector(link.getAttribute("href")))
  .filter(Boolean);

function setActiveLink(id) {
  navLinks.forEach((link) => {
    const isActive = link.getAttribute("href") === `#${id}`;
    link.classList.toggle("active", isActive);
    if (isActive) {
      link.setAttribute("aria-current", "true");
    } else {
      link.removeAttribute("aria-current");
    }
  });
}

if ("IntersectionObserver" in window && trackedSections.length) {
  const sectionObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          setActiveLink(entry.target.id);
        }
      });
    },
    { rootMargin: "-45% 0px -50% 0px" },
  );

  trackedSections.forEach((section) => sectionObserver.observe(section));
}

/* Ano actual en el footer */
const footerYear = document.getElementById("footer-year");

if (footerYear) {
  footerYear.textContent = String(new Date().getFullYear());
}
