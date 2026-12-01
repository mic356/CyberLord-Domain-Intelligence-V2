(function () {
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  const revealItems = document.querySelectorAll(
    "[data-reveal], main.wrap > :not(.flash):not(link):not(.dashboard-page), .dashboard-page > :not(script), .auth-screen, body.login-page > .card, body.result-page > .result-card"
  );

  if (!reducedMotion.matches && "IntersectionObserver" in window) {
    const revealObserver = new IntersectionObserver((entries, observer) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -24px 0px" });

    document.documentElement.classList.add("motion-enabled");
    revealItems.forEach((item) => revealObserver.observe(item));
  } else {
    revealItems.forEach((item) => item.classList.add("is-visible"));
  }

  if (reducedMotion.matches) return;

  const hero = document.querySelector(".landing-hero");
  if (!hero) return;

  const layers = hero.querySelectorAll("[data-parallax]");
  if (!layers.length) return;

  let pointerX = 0;
  let pointerY = 0;
  let frameRequested = false;

  function updateParallax() {
    frameRequested = false;
    const heroRect = hero.getBoundingClientRect();
    const viewportCenter = window.innerHeight / 2;
    const heroCenter = heroRect.top + heroRect.height / 2;
    const scrollProgress = Math.max(-1, Math.min(1, (viewportCenter - heroCenter) / window.innerHeight));

    layers.forEach((layer) => {
      const distance = Number(layer.dataset.parallax) || 0;
      const x = pointerX * distance * 0.22;
      const y = -scrollProgress * distance + pointerY * distance * 0.18;
      layer.style.transform = `translate3d(${x.toFixed(1)}px, ${y.toFixed(1)}px, 0)`;
    });
  }

  function requestParallaxUpdate() {
    if (frameRequested) return;
    frameRequested = true;
    window.requestAnimationFrame(updateParallax);
  }

  hero.addEventListener("pointermove", (event) => {
    const bounds = hero.getBoundingClientRect();
    pointerX = ((event.clientX - bounds.left) / bounds.width - 0.5) * 2;
    pointerY = ((event.clientY - bounds.top) / bounds.height - 0.5) * 2;
    requestParallaxUpdate();
  }, { passive: true });

  hero.addEventListener("pointerleave", () => {
    pointerX = 0;
    pointerY = 0;
    requestParallaxUpdate();
  });

  window.addEventListener("scroll", requestParallaxUpdate, { passive: true });
  window.addEventListener("resize", requestParallaxUpdate, { passive: true });
  requestParallaxUpdate();
})();
