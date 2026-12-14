const revealElements = document.querySelectorAll(".reveal");
const counters = document.querySelectorAll("[data-count]");
const lottieElements = document.querySelectorAll("[data-lottie]");

document.body.classList.add("is-loaded");

const prefersReducedMotion = window.matchMedia(
  "(prefers-reduced-motion: reduce)",
).matches;
const lottieAnimations = new Map();

function showElement(element) {
  element.classList.add("is-visible");
}

function animateCounter(counter) {
  if (counter.dataset.counted === "true") {
    return;
  }

  counter.dataset.counted = "true";

  const target = Number(counter.dataset.count);

  if (prefersReducedMotion || Number.isNaN(target)) {
    counter.textContent = `${target}%`;
    return;
  }

  const duration = 1100;
  const start = performance.now();

  function updateCounter(now) {
    const progress = Math.min((now - start) / duration, 1);
    const easedProgress = 1 - Math.pow(1 - progress, 3);
    const value = Math.round(target * easedProgress);

    counter.textContent = `${value}%`;

    if (progress < 1) {
      requestAnimationFrame(updateCounter);
    }
  }

  requestAnimationFrame(updateCounter);
}

function initLottie(element) {
  if (!window.lottie) {
    element.classList.add("is-lottie-unavailable");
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

  animation.addEventListener("DOMLoaded", () => {
    element.classList.add("is-lottie-ready");

    if (prefersReducedMotion) {
      animation.goToAndStop(animation.totalFrames - 1, true);
    }
  });

  lottieAnimations.set(element, animation);
  return animation;
}

function playLottie(element) {
  const animation = lottieAnimations.get(element) || initLottie(element);

  if (!animation || prefersReducedMotion) {
    return;
  }

  animation.goToAndPlay(0, true);
}

lottieElements.forEach(initLottie);

if ("IntersectionObserver" in window) {
  const revealObserver = new IntersectionObserver(
    (entries, observer) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) {
          return;
        }

        showElement(entry.target);
        observer.unobserve(entry.target);
      });
    },
    {
      threshold: 0.18,
      rootMargin: "0px 0px -8% 0px",
    },
  );

  revealElements.forEach((element) => revealObserver.observe(element));

  const counterObserver = new IntersectionObserver(
    (entries, observer) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) {
          return;
        }

        animateCounter(entry.target);
        observer.unobserve(entry.target);
      });
    },
    {
      threshold: 0.45,
    },
  );

  counters.forEach((counter) => counterObserver.observe(counter));

  const lottieObserver = new IntersectionObserver(
    (entries, observer) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) {
          return;
        }

        playLottie(entry.target);
        observer.unobserve(entry.target);
      });
    },
    {
      threshold: 0.3,
    },
  );

  lottieElements.forEach((element) => lottieObserver.observe(element));
} else {
  revealElements.forEach(showElement);
  counters.forEach(animateCounter);
  lottieElements.forEach(playLottie);
}
