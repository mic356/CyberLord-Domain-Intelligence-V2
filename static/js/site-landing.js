(function () {
  const form = document.getElementById("hero-domain-check");
  const input = document.getElementById("hero-domain");
  const resultBox = document.getElementById("hero-check-result");
  if (!form || !input || !resultBox) return;

  const render = (message, tone) => {
    resultBox.hidden = false;
    resultBox.className = "hero-check-result " + (tone || "");
    resultBox.textContent = message;
  };

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const domain = input.value.trim();
    if (!domain) return;
    const button = form.querySelector("button[type=submit]");
    button.disabled = true;
    render("Checking public signals…", "loading");
    try {
      const response = await fetch(form.action + "?domain=" + encodeURIComponent(domain), { headers: { Accept: "application/json" } });
      const payload = await response.json();
      if (!response.ok) throw new Error(payload.error || "The check could not be completed.");
      const findings = payload.result.findings || [];
      const evidence = payload.result.evidence || {};
      const status = evidence.http && evidence.http.status ? "HTTP " + evidence.http.status : "public signals received";
      render(payload.result.target + " — " + status + ". " + (findings.length ? findings.length + " item(s) need review." : "No immediate findings in this preview."), findings.length ? "has-findings" : "clear");
    } catch (error) {
      render(error.message, "error");
    } finally {
      button.disabled = false;
    }
  });

  document.querySelectorAll("[data-sample-domain]").forEach((sample) => sample.addEventListener("click", () => {
    input.value = sample.dataset.sampleDomain;
    form.requestSubmit();
  }));
})();
