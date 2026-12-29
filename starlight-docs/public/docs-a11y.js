(function () {
  function fix() {
    document.querySelectorAll('.sl-markdown-content input[type="checkbox"]').forEach(function (cb) {
      if (cb.getAttribute('aria-label')) return;
      var li = cb.closest('li');
      var label = li && li.textContent ? li.textContent.replace(/\s+/g, ' ').trim() : '';
      cb.setAttribute('aria-label', label.slice(0, 180) || 'Checklist item');
    });
    document.querySelectorAll('.sl-markdown-content table').forEach(function (table) {
      if (table.scrollWidth > table.clientWidth + 1) {
        if (!table.hasAttribute('tabindex')) table.setAttribute('tabindex', '0');
        if (!table.hasAttribute('aria-label')) {
          var cap = table.querySelector('caption');
          table.setAttribute('aria-label', (cap && cap.textContent && cap.textContent.trim()) || 'Scrollable table');
        }
      }
    });
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', fix);
  } else {
    fix();
  }
  document.addEventListener('astro:page-load', fix);
})();
