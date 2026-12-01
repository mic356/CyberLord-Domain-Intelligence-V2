(function () {
  const root = document.documentElement;
  const button = document.getElementById("theme-toggle");

  function syncTheme() {
    const light = root.dataset.theme === "light";
    if (button) {
      button.setAttribute("aria-pressed", String(light));
      button.setAttribute(
        "aria-label",
        light ? "Switch to dark theme" : "Switch to light theme"
      );
    }
    const themeColor = document.getElementById("theme-color-meta");
    if (themeColor) {
      themeColor.content = light ? "#f4f6f6" : "#11191b";
    }
  }

  syncTheme();
  if (!button) return;
  button.addEventListener("click", () => {
    const next = root.dataset.theme === "light" ? "dark" : "light";
    root.dataset.theme = next;
    try {
      localStorage.setItem("cl-theme", next);
    } catch (error) {
      // Storage can be unavailable in privacy-restricted browsers.
    }
    syncTheme();
  });
})();
