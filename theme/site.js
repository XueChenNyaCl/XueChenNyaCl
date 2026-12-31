const filter = document.querySelector('#filter');
if (filter) {
  const rows = [...document.querySelectorAll('.post-row')];
  const status = document.querySelector('#filter-status');
  const update = () => {
    const term = filter.value.trim().toLocaleLowerCase();
    let count = 0;
    rows.forEach(row => {
      const match = row.dataset.search.toLocaleLowerCase().includes(term);
      row.hidden = !match;
      if (match) count++;
    });
    status.textContent = `显示 ${count} 篇文章`;
  };
  filter.addEventListener('input', update);
  update();
}
