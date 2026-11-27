/**
 * Inricate Site Interactions
 * Progressive enhancement for mobile navigation and screenshot gallery.
 */
(function () {
  'use strict';

  function initMobileNav() {
    var toggle = document.querySelector('[data-nav-toggle]');
    var nav = document.getElementById('primary-nav');
    if (!toggle || !nav) return;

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

  document.addEventListener('DOMContentLoaded', function () {
    initMobileNav();
    initGallery();
  });
})();
