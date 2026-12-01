(function () {
  "use strict";

  const search = document.getElementById("board-search");
  const category = document.getElementById("board-category-filter");
  const posts = Array.from(document.querySelectorAll("[data-board-post]"));
  const status = document.getElementById("board-filter-status");
  const noMatches = document.getElementById("board-no-matches");
  const composer = document.getElementById("new-discussion");
  const composeLinks = document.querySelectorAll("[data-board-compose-open]");
  composeLinks.forEach((link) => {
    link.addEventListener("click", () => {
      if (composer) composer.open = true;
    });
  });
  if (composer && window.location.hash === "#new-discussion") composer.open = true;
  if (!search || !category || !status) return;

  function filterPosts() {
    const query = search.value.trim().toLocaleLowerCase();
    const selectedCategory = category.value;
    let visible = 0;

    posts.forEach((post) => {
      const matchesText = !query || (post.dataset.search || "").toLocaleLowerCase().includes(query);
      const matchesCategory = !selectedCategory || post.dataset.category === selectedCategory;
      const show = matchesText && matchesCategory;
      post.hidden = !show;
      if (show) visible += 1;
    });

    status.textContent = visible + (visible === 1 ? " discussion shown" : " discussions shown");
    if (noMatches) noMatches.hidden = visible > 0 || posts.length === 0;
  }

  search.addEventListener("input", filterPosts);
  category.addEventListener("change", filterPosts);
})();
