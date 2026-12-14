/**
 * Animaciones de la página:
 *  - .reveal        aparece al entrar en pantalla
 *  - [data-count]   contador animado (sufijo opcional en data-suffix, por defecto "%")
 *  - [data-lottie]  animación Lottie (SVG): se carga al acercarse a la
 *                   pantalla y se reproduce una vez cuando es visible
 */
(() => {
  const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const revealElements = document.querySelectorAll(".reveal");
  const counters = document.querySelectorAll("[data-count]");
  const lottieElements = document.querySelectorAll("[data-lottie]");
  const lottieAnimations = new Map();

  document.body.classList.add("is-loaded");

  /* ---------- Reveal ---------- */

  // Al terminar de aparecer se marca con .is-revealed: así el hover ya no
  // arrastra el retraso escalonado de la aparición.
  const REVEAL_DURATION = 1000;

  function showElement(element) {
    element.classList.add("is-visible");

    window.setTimeout(() => {
      element.classList.add("is-revealed");
      element.querySelectorAll(".feature-item").forEach((item) => item.classList.add("is-revealed"));
    }, REVEAL_DURATION);
  }

  /* ---------- Contadores ---------- */

  const COUNTER_DURATION = 1100;

  function animateCounter(counter) {
    const target = Number(counter.dataset.count);
    const suffix = counter.dataset.suffix ?? "%";

    if (prefersReducedMotion || Number.isNaN(target)) {
      counter.textContent = `${target}${suffix}`;
      return;
    }

    const start = performance.now();

    function update(now) {
      const progress = Math.min((now - start) / COUNTER_DURATION, 1);
      const eased = 1 - Math.pow(1 - progress, 3);

      counter.textContent = `${Math.round(target * eased)}${suffix}`;

      if (progress < 1) {
        requestAnimationFrame(update);
      }
    }

    requestAnimationFrame(update);
  }

  /* ---------- Lottie ---------- */

  function loadLottie(element) {
    if (lottieAnimations.has(element)) {
      return lottieAnimations.get(element);
    }

    if (!window.lottie) {
      return null;
    }

    const animation = window.lottie.loadAnimation({
      container: element,
      renderer: "svg",
      loop: false,
      autoplay: false,
      path: element.dataset.lottie,
      rendererSettings: {
        preserveAspectRatio: "xMidYMid meet",
        progressiveLoad: true,
      },
    });

    animation.isReady = false;
    animation.addEventListener("DOMLoaded", () => {
      animation.isReady = true;

      // data-lottie-overflow: no recortar al borde de la composición
      // (para sombras que se salen del lienzo).
      if (element.hasAttribute("data-lottie-overflow")) {
        const svg = element.querySelector("svg");
        if (svg) {
          svg.style.overflow = "visible";
          const root = svg.querySelector(":scope > g[clip-path]");
          if (root) root.removeAttribute("clip-path");
        }
      }

      if (prefersReducedMotion) {
        animation.goToAndStop(animation.totalFrames - 1, true);
      } else if (animation.playWhenReady) {
        animation.goToAndPlay(0, true);
      }
    });

    lottieAnimations.set(element, animation);
    return animation;
  }

  function playLottie(element) {
    const animation = loadLottie(element);

    if (!animation || prefersReducedMotion) {
      return;
    }

    if (animation.isReady) {
      animation.goToAndPlay(0, true);
    } else {
      animation.playWhenReady = true;
    }
  }

  /* ---------- Observadores ---------- */

  // Ejecuta `callback` una sola vez por elemento cuando entra en pantalla.
  function onceVisible(elements, callback, options) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          observer.unobserve(entry.target);
          callback(entry.target);
        }
      });
    }, options);

    elements.forEach((element) => observer.observe(element));
  }

  if ("IntersectionObserver" in window) {
    onceVisible(revealElements, showElement, { threshold: 0.18, rootMargin: "0px 0px -8% 0px" });
    onceVisible(counters, animateCounter, { threshold: 0.45 });
    // Precarga el JSON cuando falta poco para verlo...
    onceVisible(lottieElements, loadLottie, { rootMargin: "400px 0px" });
    // ...y lo reproduce cuando ya es visible.
    onceVisible(lottieElements, playLottie, { threshold: 0.3 });
  } else {
    revealElements.forEach(showElement);
    counters.forEach(animateCounter);
    lottieElements.forEach(playLottie);
  }

  /* ---------- Preguntas frecuentes: apertura y cierre suaves ---------- */

  const ACCORDION_OPTIONS = { duration: 450, easing: "cubic-bezier(0.22, 1, 0.36, 1)" };

  document.querySelectorAll("details.faq-item").forEach((details) => {
    const summary = details.querySelector("summary");
    let animation = null;

    if (!summary || prefersReducedMotion || !details.animate) {
      return;
    }

    function finish(open) {
      details.open = open;
      details.classList.remove("is-closing");
      details.style.overflow = "";
      animation = null;
    }

    summary.addEventListener("click", (event) => {
      event.preventDefault();

      if (animation) {
        return;
      }

      const startHeight = details.offsetHeight;
      const borders = details.offsetHeight - details.clientHeight;
      details.style.overflow = "hidden";

      if (details.open) {
        details.classList.add("is-closing");
        animation = details.animate(
          { height: [`${startHeight}px`, `${summary.offsetHeight + borders}px`] },
          ACCORDION_OPTIONS,
        );
        animation.onfinish = () => finish(false);
      } else {
        details.open = true;
        animation = details.animate(
          { height: [`${startHeight}px`, `${details.offsetHeight}px`] },
          ACCORDION_OPTIONS,
        );
        animation.onfinish = () => finish(true);
      }
    });
  });

  /* ---------- Año del footer ---------- */

  const footerYear = document.getElementById("footer-year");

  if (footerYear) {
    footerYear.textContent = String(new Date().getFullYear());
  }
})();
