/**
 * Inricate Site Interactions
 * Progressive enhancement for mobile navigation (Editorial & Strata),
 * screenshot galleries, automatic click-to-zoom lightbox, and scroll reveals.
 */
(function () {
  'use strict';

  function initMobileNav() {
    var toggle = document.querySelector('[data-nav-toggle]');
    var nav = document.getElementById('primary-nav');
    if (toggle && nav) {
      toggle.addEventListener('click', function () {
        var expanded = toggle.getAttribute('aria-expanded') === 'true';
        toggle.setAttribute('aria-expanded', String(!expanded));
        nav.classList.toggle('is-open', !expanded);
      });

      document.addEventListener('keydown', function (event) {
        if (event.key === 'Escape' && nav.classList.contains('is-open')) {
          toggle.setAttribute('aria-expanded', 'false');
          nav.classList.remove('is-open');
          toggle.focus();
        }
      });
    }

    var strataSidebar = document.getElementById('strata-sidebar');
    var strataToggle = document.getElementById('strata-menu-btn');
    if (strataSidebar && strataToggle) {
      strataToggle.addEventListener('click', function () {
        var open = strataSidebar.classList.toggle('is-open');
        strataToggle.setAttribute('aria-expanded', String(open));
      });

      strataSidebar.querySelectorAll('.strata-nav a').forEach(function (link) {
        link.addEventListener('click', function () {
          strataSidebar.classList.remove('is-open');
          strataToggle.setAttribute('aria-expanded', 'false');
        });
      });

      document.addEventListener('keydown', function (event) {
        if (event.key === 'Escape' && strataSidebar.classList.contains('is-open')) {
          strataSidebar.classList.remove('is-open');
          strataToggle.setAttribute('aria-expanded', 'false');
          strataToggle.focus();
        }
      });
    }
  }

  function initGallery() {
    var stageImg = document.querySelector('[data-gallery-stage]');
    var stageCaption = document.querySelector('[data-gallery-caption]');
    var thumbs = document.querySelectorAll('[data-gallery-thumb]');
    if (!stageImg || !thumbs.length) return;

    thumbs.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var src = btn.getAttribute('data-src');
        var alt = btn.getAttribute('data-alt');
        var caption = btn.getAttribute('data-caption');

        if (src) stageImg.src = src;
        if (alt) stageImg.alt = alt;
        if (stageCaption && caption) stageCaption.textContent = caption;

        thumbs.forEach(function (other) {
          other.setAttribute('aria-pressed', other === btn ? 'true' : 'false');
        });
      });
    });
  }

  function initLightbox() {
    var dialog = document.getElementById('inricate-lightbox');
    if (!dialog) return;
    var img = document.getElementById('inricate-lightbox-img');
    var title = document.getElementById('inricate-lightbox-title');
    var closeBtn = document.getElementById('inricate-lightbox-close');

    function openLightbox(src, label) {
      if (img && src) {
        img.src = src;
        img.alt = label || '';
      }
      if (title) title.textContent = label || '';
      if (typeof dialog.showModal === 'function') dialog.showModal();
    }

    document.querySelectorAll('[data-lightbox-src]').forEach(function (trigger) {
      trigger.addEventListener('click', function () {
        openLightbox(
          trigger.getAttribute('data-lightbox-src'),
          trigger.getAttribute('data-lightbox-title') || ''
        );
      });
    });

    document.querySelectorAll('.screenshot-frame img').forEach(function (shot) {
      shot.setAttribute('tabindex', '0');
      shot.setAttribute('role', 'button');
      shot.addEventListener('click', function () {
        openLightbox(shot.currentSrc || shot.src, shot.alt || '');
      });
      shot.addEventListener('keydown', function (event) {
        if (event.key === 'Enter' || event.key === ' ') {
          event.preventDefault();
          openLightbox(shot.currentSrc || shot.src, shot.alt || '');
        }
      });
    });

    if (closeBtn) {
      closeBtn.addEventListener('click', function () { dialog.close(); });
    }
    dialog.addEventListener('click', function (event) {
      if (event.target === dialog) dialog.close();
    });
  }

  function initScrollReveal() {
    if (!('IntersectionObserver' in window)) return;
    if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

    var targets = document.querySelectorAll('.strata-main .section, .ed-row, .ed-promise');
    if (!targets.length) return;

    targets.forEach(function (el) {
      el.classList.add('js-reveal');
    });

    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.08, rootMargin: '0px 0px -30px 0px' });

    targets.forEach(function (el) {
      observer.observe(el);
    });
  }

  document.addEventListener('DOMContentLoaded', function () {
    initMobileNav();
    initGallery();
    initLightbox();
    initScrollReveal();
  });
})();
