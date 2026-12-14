/**
 * Intro del hero: el video arranca a pantalla completa y se encoge
 * hasta ocupar el marco del hero. Luego se muestran la navbar y el titulo.
 */
(() => {
  const introVideo = document.getElementById("intro-video");
  const heroVideoFrame = document.querySelector(".hero-video-frame");
  const EASING = "1.05s cubic-bezier(0.76, 0, 0.24, 1)";
  const ANIMATED_PROPS = ["top", "left", "width", "height", "border-radius"];
  const FALLBACK_TIMEOUT = 1400;

  function finishIntro() {
    document.body.classList.remove("intro-loading");
    document.body.classList.add("intro-done");
  }

  function playHeroIntro() {
    const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    if (!introVideo || !heroVideoFrame || prefersReducedMotion) {
      introVideo?.remove();
      finishIntro();
      return;
    }

    window.scrollTo(0, 0);

    const target = heroVideoFrame.getBoundingClientRect();
    const targetRadius = window.getComputedStyle(heroVideoFrame).borderRadius;

    Object.assign(introVideo.style, {
      inset: "0 auto auto 0",
      width: "100vw",
      height: "100vh",
      transition: "none",
    });

    // Doble rAF: asegura que el estado inicial se pinte antes de animar.
    window.requestAnimationFrame(() => {
      window.requestAnimationFrame(() => {
        Object.assign(introVideo.style, {
          transition: ANIMATED_PROPS.map((prop) => `${prop} ${EASING}`).join(", "),
          top: `${target.top}px`,
          left: `${target.left}px`,
          width: `${target.width}px`,
          height: `${target.height}px`,
          borderRadius: targetRadius,
        });
      });
    });

    let finished = false;

    function completeIntro() {
      if (finished) {
        return;
      }

      finished = true;
      introVideo.remove();
      finishIntro();
    }

    introVideo.addEventListener("transitionend", (event) => {
      if (event.propertyName === "width") {
        completeIntro();
      }
    });

    window.setTimeout(completeIntro, FALLBACK_TIMEOUT);
  }

  window.addEventListener("load", playHeroIntro);
})();
