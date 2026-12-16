(function () {
  var MERMAID_CDN = 'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs';

  function extractCode(pre) {
    var lines = pre.querySelectorAll('.ec-line');
    if (lines.length) {
      return Array.prototype.map
        .call(lines, function (el) {
          return el.textContent || '';
        })
        .join('\n');
    }
    return pre.textContent || '';
  }

  function currentTheme() {
    return document.documentElement.getAttribute('data-theme') === 'light' ? 'neutral' : 'dark';
  }

  async function renderAll() {
    var blocks = document.querySelectorAll('pre[data-language="mermaid"]');
    if (!blocks.length) return;

    var mod = await import(MERMAID_CDN);
    var mermaid = mod.default;

    var containers = [];
    blocks.forEach(function (pre) {
      var code = extractCode(pre).trim();
      if (!code) return;
      var host = pre.closest('.expressive-code') || pre;
      var wrap = document.createElement('div');
      wrap.className = 'mermaid-diagram';
      wrap.setAttribute('data-mermaid-source', code);
      var target = document.createElement('pre');
      target.className = 'mermaid';
      target.textContent = code;
      wrap.appendChild(target);
      host.replaceWith(wrap);
      containers.push(wrap);
    });

    if (!containers.length) return;

    async function draw() {
      mermaid.initialize({
        startOnLoad: false,
        theme: currentTheme(),
        securityLevel: 'loose',
        fontFamily: '-apple-system, BlinkMacSystemFont, "SF Pro Text", system-ui, sans-serif',
      });
      for (var i = 0; i < containers.length; i++) {
        var wrap = containers[i];
        var src = wrap.getAttribute('data-mermaid-source');
        var id = 'inricate-mermaid-' + i + '-' + Date.now();
        try {
          var res = await mermaid.render(id, src);
          wrap.innerHTML = res.svg;
        } catch (err) {
          // Leave readable pre if syntax fails
        }
      }
    }

    await draw();

    var lastTheme = currentTheme();
    var observer = new MutationObserver(function () {
      var next = currentTheme();
      if (next !== lastTheme) {
        lastTheme = next;
        draw();
      }
    });
    observer.observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  }

  function injectBackLink() {
    if (document.querySelector('.back-to-app-link')) return;
    var isEs = window.location.pathname.indexOf('/docs/bi/es/') === 0;
    var href = isEs ? '/es/products/bi-studio/' : '/products/bi-studio/';
    var label = isEs ? 'Volver a Decode BI' : 'Back to Decode BI';

    var link = document.createElement('a');
    link.className = 'back-to-app-link';
    link.href = href;
    link.innerHTML = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="15 18 9 12 15 6"></polyline></svg><span>' + label + '</span>';

    var rightGroup = document.querySelector('.header .right-group');
    if (rightGroup) {
      rightGroup.insertBefore(link, rightGroup.firstChild);
    } else {
      var titleWrap = document.querySelector('.header .title-wrapper');
      if (titleWrap && titleWrap.parentElement) {
        titleWrap.parentElement.appendChild(link);
      }
    }
  }

  function initAll() {
    injectBackLink();
    renderAll();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initAll);
  } else {
    initAll();
  }
})();
