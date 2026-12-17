/* JustyBase homepage — small, dependency-free interactions. */
(function () {
  'use strict';

  var root = document.documentElement;

  /* ---------- theme ---------- */
  var themeBtn = document.querySelector('[data-theme-toggle]');

  function syncThemeButton() {
    if (!themeBtn) return;
    var dark = root.dataset.theme === 'dark';
    themeBtn.setAttribute('aria-pressed', String(dark));
    themeBtn.setAttribute('aria-label', dark ? themeBtn.dataset.labelLight : themeBtn.dataset.labelDark);
  }

  function setTheme(theme, persist) {
    root.dataset.theme = theme;
    syncThemeButton();
    if (persist) {
      try { localStorage.setItem('justybase-theme', theme); } catch (e) { /* ignore */ }
    }
  }

  syncThemeButton();
  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      setTheme(root.dataset.theme === 'dark' ? 'light' : 'dark', true);
    });
  }

  /* ---------- header state + scroll spy ---------- */
  var header = document.querySelector('[data-header]');
  var sections = ['apps', 'libraries', 'stack', 'approach']
    .map(function (id) { return document.getElementById(id); })
    .filter(Boolean);
  var navLinks = {};
  Array.prototype.forEach.call(document.querySelectorAll('.nav-links a[href^="#"]'), function (a) {
    navLinks[a.getAttribute('href').slice(1)] = a;
  });

  var ticking = false;
  function onScroll() {
    if (ticking) return;
    ticking = true;
    window.requestAnimationFrame(function () {
      ticking = false;
      if (header) header.classList.toggle('is-scrolled', window.scrollY > 8);
      var probe = window.scrollY + window.innerHeight * 0.35;
      var active = '';
      sections.forEach(function (s) {
        var top = s.getBoundingClientRect().top + window.scrollY;
        if (top <= probe) active = s.id;
      });
      Object.keys(navLinks).forEach(function (id) {
        navLinks[id].classList.toggle('is-active', id === active);
      });
    });
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  onScroll();

  /* ---------- mobile menu ---------- */
  var menuBtn = document.querySelector('[data-menu-toggle]');
  var menu = document.getElementById('mobile-menu');

  function setMenu(open) {
    if (!menuBtn || !menu) return;
    menu.hidden = !open;
    menuBtn.setAttribute('aria-expanded', String(open));
    menuBtn.setAttribute('aria-label', open ? menuBtn.dataset.closeLabel : menuBtn.dataset.openLabel);
  }

  if (menuBtn && menu) {
    menuBtn.addEventListener('click', function (event) {
      event.stopPropagation();
      setMenu(menu.hidden);
    });
    menu.addEventListener('click', function (event) {
      if (event.target.closest('a')) setMenu(false);
    });
    document.addEventListener('click', function (event) {
      if (!menu.hidden && !menu.contains(event.target) && !menuBtn.contains(event.target)) setMenu(false);
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && !menu.hidden) {
        setMenu(false);
        menuBtn.focus();
      }
    });
  }

  /* ---------- library filter ---------- */
  var filterButtons = Array.prototype.slice.call(document.querySelectorAll('[data-filter]'));
  var filterCards = Array.prototype.slice.call(document.querySelectorAll('.lib-card[data-category]'));
  var ctaCard = document.querySelector('.lib-card[data-cta]');

  if (filterButtons.length) {
    filterButtons.forEach(function (btn) {
      var key = btn.dataset.filter;
      var countEl = btn.querySelector('.filter-count');
      if (!countEl) return;
      var count = key === 'all'
        ? filterCards.length
        : filterCards.filter(function (card) { return card.dataset.category === key; }).length;
      countEl.textContent = String(count);
    });

    filterButtons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var value = btn.dataset.filter;
        filterButtons.forEach(function (b) { b.setAttribute('aria-pressed', String(b === btn)); });
        filterCards.forEach(function (card) {
          card.hidden = value !== 'all' && card.dataset.category !== value;
        });
        if (ctaCard) ctaCard.hidden = value !== 'all';
      });
    });
  }

  /* ---------- copy install command ---------- */
  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      var ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', '');
      ta.style.position = 'fixed';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      try {
        document.execCommand('copy') ? resolve() : reject(new Error('copy failed'));
      } catch (err) {
        reject(err);
      }
      ta.remove();
    });
  }

  Array.prototype.forEach.call(document.querySelectorAll('.copy-btn[data-copy]'), function (btn) {
    var timer = null;
    btn.addEventListener('click', function () {
      var text = btn.dataset.copy;
      var originalLabel = btn.getAttribute('aria-label');
      var originalTitle = btn.getAttribute('title');
      copyText(text).then(function () {
        btn.classList.add('is-copied');
        btn.setAttribute('aria-label', btn.dataset.copiedLabel || 'Copied');
        btn.setAttribute('title', btn.dataset.copiedLabel || 'Copied');
        window.clearTimeout(timer);
        timer = window.setTimeout(function () {
          btn.classList.remove('is-copied');
          btn.setAttribute('aria-label', originalLabel);
          btn.setAttribute('title', originalTitle);
        }, 1800);
      }).catch(function () { /* clipboard unavailable: ignore */ });
    });
  });

  /* ---------- lightbox ---------- */
  var zoomables = Array.prototype.slice.call(document.querySelectorAll('img[data-zoom]'));
  if (zoomables.length) {
    var overlay = document.createElement('div');
    overlay.className = 'lightbox';
    overlay.setAttribute('role', 'dialog');
    overlay.setAttribute('aria-modal', 'true');
    overlay.setAttribute('aria-label', document.body.dataset.lbLabel || 'Screenshot preview');
    overlay.innerHTML =
      '<button class="lb-close" type="button" aria-label="' + (document.body.dataset.lbClose || 'Close preview') + '">' +
      '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>' +
      '</button>' +
      '<figure class="lb-stage"><img src="" alt=""><figcaption></figcaption></figure>';
    document.body.appendChild(overlay);

    var lbImg = overlay.querySelector('img');
    var lbCap = overlay.querySelector('figcaption');
    var lbClose = overlay.querySelector('.lb-close');
    var lastTrigger = null;

    function openLightbox(img) {
      lastTrigger = img;
      lbImg.src = img.currentSrc || img.src;
      lbImg.alt = img.alt || '';
      lbCap.textContent = img.dataset.caption || img.alt || '';
      overlay.classList.add('is-open');
      document.body.classList.add('lb-open');
      lbClose.focus();
    }

    function closeLightbox() {
      overlay.classList.remove('is-open');
      document.body.classList.remove('lb-open');
      lbImg.removeAttribute('src');
      if (lastTrigger) lastTrigger.focus();
      lastTrigger = null;
    }

    zoomables.forEach(function (img) {
      img.addEventListener('click', function () { openLightbox(img); });
      img.addEventListener('keydown', function (event) {
        if (event.key === 'Enter' || event.key === ' ') {
          event.preventDefault();
          openLightbox(img);
        }
      });
    });

    lbClose.addEventListener('click', closeLightbox);
    overlay.addEventListener('click', function (event) {
      if (event.target === overlay) closeLightbox();
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && overlay.classList.contains('is-open')) closeLightbox();
    });
  }

  /* ---------- reveal on scroll ---------- */
  var revealables = Array.prototype.slice.call(document.querySelectorAll('.reveal'));
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  if (revealables.length) {
    if (reduceMotion || !('IntersectionObserver' in window)) {
      revealables.forEach(function (el) { el.classList.add('is-in'); });
    } else {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-in');
            io.unobserve(entry.target);
          }
        });
      }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });

      revealables.forEach(function (el) { io.observe(el); });

      /* make sure printing never hides anything below the fold */
      window.addEventListener('beforeprint', function () {
        revealables.forEach(function (el) { el.classList.add('is-in'); });
      });
    }
  }
})();
