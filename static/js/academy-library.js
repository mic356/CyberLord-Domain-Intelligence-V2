(() => {
  const search = document.getElementById('library-search');
  const category = document.getElementById('library-category');
  const plan = document.getElementById('library-plan');
  const grid = document.getElementById('library-grid');
  const status = document.getElementById('library-results');
  const empty = document.getElementById('library-empty');
  if (!search || !category || !plan || !grid) return;
  const cards = [...grid.querySelectorAll('[data-library-book]')];
  const filter = () => {
    const query = search.value.trim().toLocaleLowerCase();
    const selected = category.value;
    const selectedPlan = plan.value;
    let visible = 0;
    cards.forEach(card => {
      const matches = (!query || card.dataset.search.toLocaleLowerCase().includes(query)) &&
        (!selected || card.dataset.category === selected) &&
        (!selectedPlan || card.dataset.plan === selectedPlan);
      card.hidden = !matches;
      if (matches) visible++;
    });
    if (status) status.textContent = `${visible} ${visible === 1 ? 'book' : 'books'} in the collection`;
    if (empty) empty.hidden = visible !== 0;
  };
  search.addEventListener('input', filter);
  category.addEventListener('change', filter);
  plan.addEventListener('change', filter);
  filter();
})();
