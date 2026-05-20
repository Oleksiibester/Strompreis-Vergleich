/* =============================================================
   stromanbietervergleich.com — main.js
   Progressive Enhancement: Mobile Menü, Reveals, kleine UX.
   Die Seite funktioniert vollständig ohne JS (FAQ via <details>).
   ============================================================= */
(function () {
  'use strict';

  // JS-Marker setzen — die reveal-CSS-Animationen sind sonst inaktiv,
  // damit Nutzer ohne JavaScript Inhalte trotzdem vollständig sehen.
  document.documentElement.classList.add('js');

  // ----- Mobile Menü -----
  const toggle = document.querySelector('.nav-toggle');
  const menu = document.querySelector('.mobile-menu');
  if (toggle && menu) {
    toggle.addEventListener('click', () => {
      const open = menu.classList.toggle('open');
      toggle.setAttribute('aria-expanded', String(open));
      document.body.style.overflow = open ? 'hidden' : '';
    });
    // Beim Klick auf Link schließen
    menu.querySelectorAll('a').forEach((a) => {
      a.addEventListener('click', () => {
        menu.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
        document.body.style.overflow = '';
      });
    });
    // Schließen bei Escape
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && menu.classList.contains('open')) {
        menu.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
        document.body.style.overflow = '';
      }
    });
  }

  // ----- Scroll-Reveal -----
  // Bewusst defensiv: großzügiger rootMargin (Elemente erscheinen früh, auch
  // wenn der Nutzer schnell scrollt) + Sicherheits-Timer, der nach 1,2 s
  // alle übrigen Reveals sichtbar schaltet, falls der Observer auf dem Gerät
  // aus irgendeinem Grund nicht greift (Screenshot-Tools, alte Browser, etc.).
  const reveals = document.querySelectorAll('.reveal');
  const showAll = () => reveals.forEach((el) => el.classList.add('visible'));
  if (reveals.length && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('visible');
            io.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.05, rootMargin: '0px 0px 25% 0px' }
    );
    reveals.forEach((el) => io.observe(el));
    // Fallback: spätestens nach 1,2 Sekunden alles zeigen.
    window.setTimeout(showAll, 1200);
  } else {
    showAll();
  }

  // ----- FAQ: nur eines auf einmal geöffnet (optional, sanfte UX) -----
  const faqLists = document.querySelectorAll('.faq-list');
  faqLists.forEach((list) => {
    const items = list.querySelectorAll('details.faq-item');
    items.forEach((item) => {
      item.addEventListener('toggle', () => {
        if (item.open) {
          items.forEach((other) => {
            if (other !== item) other.open = false;
          });
        }
      });
    });
  });

  // ----- Aktueller Pfad als aria-current="page" für Navigation -----
  const path = window.location.pathname.replace(/\/index\.html?$/, '/');
  document.querySelectorAll('.main-nav a, .mobile-menu a').forEach((a) => {
    const href = a.getAttribute('href');
    if (!href) return;
    const normalized = href.replace(/\/index\.html?$/, '/');
    if (normalized === path || (normalized !== '/' && path.startsWith(normalized))) {
      a.setAttribute('aria-current', 'page');
    }
  });

  // ----- Aktuelles Jahr im Footer -----
  const yearEl = document.getElementById('current-year');
  if (yearEl) yearEl.textContent = new Date().getFullYear();
})();
