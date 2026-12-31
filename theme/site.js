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

const homePage = document.querySelector('.home-page');
if (homePage) {
  const nav = [...document.querySelectorAll('header nav a[data-nav]')];
  const projects = document.querySelector('#projects');
  const latest = document.querySelector('.latest');
  const header = document.querySelector('.site-header');
  let pending = false;
  const updateNav = () => {
    const threshold = header.getBoundingClientRect().height + 45;
    const current = projects.getBoundingClientRect().top <= threshold
      ? (latest.getBoundingClientRect().top <= threshold ? '' : 'projects')
      : 'home';
    nav.forEach(link => {
      if (link.dataset.nav === current) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    });
    pending = false;
  };
  window.addEventListener('scroll', () => {
    if (!pending) {
      pending = true;
      requestAnimationFrame(updateNav);
    }
  }, { passive: true });
  window.addEventListener('resize', updateNav);
  nav.find(link => link.dataset.nav === 'home')?.addEventListener('click', event => {
    if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    history.replaceState(null, '', location.pathname);
    window.scrollTo({ top: 0, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth' });
  });
  updateNav();
}
if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('is-visible');
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.08 });
  document.querySelectorAll('[data-reveal]').forEach(section => {
    section.classList.add('motion-ready');
    observer.observe(section);
  });
}
