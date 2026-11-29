/* Shared page chrome for every page: sticky nav state, mobile menu and the footer accordion. */

export function initChrome() {
  const nav = document.querySelector('[data-nav]');
  const syncNav = () => nav?.classList.toggle('is-scrolled', window.scrollY > 8);
  window.addEventListener('scroll', syncNav, { passive: true });
  syncNav();

  const menuBtn = document.querySelector('[data-menu-toggle]');
  const menu = document.getElementById('mobile-menu');
  const setMenu = (open) => {
    if (!menu || !menuBtn) return;
    menu.hidden = !open;
    menuBtn.setAttribute('aria-expanded', String(open));
    menuBtn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    nav.classList.toggle('menu-open', open);
  };
  menuBtn?.addEventListener('click', () => setMenu(menu.hidden));
  menu?.addEventListener('click', (e) => {
    if (e.target.closest('a')) setMenu(false);
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && menu && !menu.hidden) {
      setMenu(false);
      menuBtn.focus();
    }
  });

  // Footer: open columns on tablet/desktop, a tidy accordion on phones.
  const cols = [...document.querySelectorAll('.foot-col')];
  const wide = matchMedia('(min-width: 720px)');
  const syncCols = () => cols.forEach((d) => (d.open = wide.matches));
  wide.addEventListener('change', syncCols);
  syncCols();
  cols.forEach((d) =>
    d.querySelector('summary').addEventListener('click', (e) => {
      if (wide.matches) e.preventDefault(); // columns stay open on larger screens
    }),
  );

  return { setMenu };
}
