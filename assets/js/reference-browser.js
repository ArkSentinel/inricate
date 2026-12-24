(function () {
  const root = document.getElementById('ref-browser');
  if (!root) return;

  const lang = document.documentElement.lang === 'es' ? 'es' : 'en';
  const dataBase = root.getAttribute('data-base') || '../../assets/data/';
  const docsBase = root.getAttribute('data-docs-base') || '../../docs/bi/' + lang + '/';

  const catalogSelect = document.getElementById('ref-catalog');
  const searchInput = document.getElementById('ref-search');
  const familySelect = document.getElementById('ref-family');
  const statusSelect = document.getElementById('ref-status');
  const summaryEl = document.getElementById('ref-summary');
  const headEl = document.getElementById('ref-thead');
  const bodyEl = document.getElementById('ref-tbody');

  const LABELS = {
    en: {
      allFamilies: 'All families',
      allStatuses: 'All availability',
      showing: 'Showing',
      of: 'of',
      items: 'entries',
      loading: 'Loading catalog...',
      error: 'Failed to load catalog.',
      cols: {
        dax: ['Name', 'Family', 'Return Type', 'Availability', 'Signature'],
        m: ['Name', 'Family', 'Return Type', 'Availability', 'Compatibility'],
        etl: ['Operation', 'Category', 'Engine', 'macOS UI', 'Notes'],
        visuals: ['Visual', 'Wire ID', 'Category', 'Measures / Dims'],
        cli: ['Binary', 'Command / Mode', 'Description'],
        mcp: ['Server', 'Tool', 'Access', 'Description'],
        errors: ['Scope', 'Code / Kind', 'Description'],
        formats: ['Format', 'Import', 'Export', 'Roundtrip', 'Notes']
      }
    },
    es: {
      allFamilies: 'Todas las familias',
      allStatuses: 'Todas las disponibilidades',
      showing: 'Mostrando',
      of: 'de',
      items: 'elementos',
      loading: 'Cargando catálogo...',
      error: 'Error al cargar el catálogo.',
      cols: {
        dax: ['Nombre', 'Familia', 'Retorno', 'Disponibilidad', 'Sintaxis'],
        m: ['Nombre', 'Familia', 'Retorno', 'Disponibilidad', 'Compatibilidad'],
        etl: ['Operación', 'Categoría', 'Motor', 'UI macOS', 'Notas'],
        visuals: ['Visualización', 'ID', 'Categoría', 'Medidas / Dims'],
        cli: ['Binario', 'Comando / Modo', 'Descripción'],
        mcp: ['Servidor', 'Herramienta', 'Acceso', 'Descripción'],
        errors: ['Ámbito', 'Código / Tipo', 'Descripción'],
        formats: ['Formato', 'Importación', 'Exportación', 'Roundtrip', 'Notas']
      }
    }
  }[lang];

  const STATUS_LABELS = {
    es: {
      SUPPORTED_VERIFIED: 'Disponible',
      SUPPORTED_LOCAL_ONLY: 'Disponible',
      PARTIAL: 'Soporte parcial',
      KNOWN_DIVERGENCE: 'Diferencia conocida',
      RAVEL_EXTENSION: 'Extensión de Decode BI',
      UNSUPPORTED: 'No disponible',
      UNVERIFIED: 'No disponible',
      implemented: 'Disponible',
      partial: 'Soporte parcial'
    },
    en: {
      SUPPORTED_VERIFIED: 'Available',
      SUPPORTED_LOCAL_ONLY: 'Available',
      PARTIAL: 'Partial support',
      KNOWN_DIVERGENCE: 'Known difference',
      RAVEL_EXTENSION: 'Decode BI extension',
      UNSUPPORTED: 'Not available',
      UNVERIFIED: 'Not available',
      implemented: 'Available',
      partial: 'Partial support'
    }
  }[lang];

  function availabilityLabel(code) {
    return STATUS_LABELS[code] || code || (lang === 'es' ? 'No disponible' : 'Not available');
  }

  const cache = {};
  let currentRows = [];

  function escapeHtml(s) {
    return String(s ?? '').replace(/[&<>"']/g, (c) => ({
      '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
    }[c]));
  }

  function normalizeCatalog(kind, json) {
    if (kind === 'dax') {
      return (json.functions || []).map((f) => ({
        name: f.name,
        family: f.family || 'Other',
        status: availabilityLabel(f.compatibility_status || 'UNVERIFIED'),
        returnType: f.return_type || 'Any',
        sig: f.signature || '',
        href: docsBase + 'ravel/functions/' + f.slug + '/',
        search: `${f.name} ${f.family} ${f.signature} ${f.compatibility_status} ${availabilityLabel(f.compatibility_status)} ${f.return_type}`.toLowerCase()
      }));
    }
    if (kind === 'm') {
      return (json.functions || []).map((f) => {
        const slug = f.name === '#table' ? 'hash-table' : f.name.toLowerCase().replace(/\./g, '-');
        return {
          name: f.name,
          family: f.family || 'Other',
          status: availabilityLabel(f.compatibility_status || 'PARTIAL'),
          impl: availabilityLabel(f.implementation_status || 'implemented'),
          returnType: f.return_type || 'any',
          href: docsBase + 'etl/functions/' + slug + '/',
          search: `${f.name} ${f.family} ${f.implementation_status} ${f.compatibility_status}`.toLowerCase()
        };
      });
    }
    if (kind === 'etl') {
      return (json.operations || []).map((o) => ({
        name: o.name,
        family: o.category || 'Transform',
        status: o.exposed_in_macos_ui ? 'UI + IR' : 'IR / Engine',
        engine: o.execution_backend || 'DataFusion / Arrow',
        ui: o.exposed_in_macos_ui ? 'Yes' : 'No',
        notes: (lang === 'es' ? o.description_es : o.description_en) || o.notes || '',
        search: `${o.name} ${o.category} ${o.execution_backend || ''}`.toLowerCase()
      }));
    }
    if (kind === 'visuals') {
      return (json.visualizations || []).map((v) => ({
        name: v.display_name || v.kind,
        family: v.is_static ? 'Static Chrome' : (v.is_categorical ? 'Categorical' : 'Scalar / KPI'),
        status: v.is_queryable ? 'Queryable' : 'Static',
        wire: v.wire_name || v.kind,
        reqs: `M: ${v.measure_constraint || '0+'} | D: ${v.dimension_constraint || '0+'}`,
        href: docsBase + 'prisma/visualizations/' + (v.wire_name || v.kind).replace(/_/g, '-') + '/',
        search: `${v.kind} ${v.wire_name} ${v.display_name || ''}`.toLowerCase()
      }));
    }
    if (kind === 'cli') {
      const rows = [];
      (json.binaries || []).forEach((b) => {
        if (b.binary === 'obid') return;
        const list = b.commands || b.modes || [{ name: b.binary, description: b.description || '' }];
        list.forEach((c) => {
          rows.push({
            name: c.name || c.command || c.flag || b.binary,
            family: b.binary,
            status: 'CLI',
            desc: c.description || c.summary || '',
            search: `${b.binary} ${c.name || c.command || ''} ${c.description || ''}`.toLowerCase()
          });
        });
      });
      return rows;
    }
    if (kind === 'mcp') {
      const rows = [];
      (json.servers || []).forEach((s) => {
        if (s.server === 'obid-mcp') return;
        (s.tools || []).forEach((t) => {
          rows.push({
            name: t.name,
            family: s.server,
            status: t.read_only ? 'ReadOnly' : 'ReadWrite',
            desc: t.description || '',
            search: `${s.server} ${t.name} ${t.description || ''}`.toLowerCase()
          });
        });
      });
      return rows;
    }
    if (kind === 'errors') {
      const rows = [];
      (json.ravel_eval_errors || []).forEach((e) => rows.push({
        name: e.kind, family: 'Ravel EvalError', status: 'EvalError', desc: e.meaning || e.description || '',
        search: `ravel eval ${e.kind} ${e.meaning || ''}`.toLowerCase()
      }));
      (json.ravel_model_errors || []).forEach((e) => rows.push({
        name: e.kind, family: 'Ravel ModelError', status: 'ModelError', desc: e.meaning || e.description || '',
        search: `ravel model ${e.kind} ${e.meaning || ''}`.toLowerCase()
      }));
      return rows;
    }
    if (kind === 'formats') {
      return (json.formats || []).filter((f) => f.format !== '.obid').map((f) => ({
        name: f.format,
        family: f.category || 'Format',
        status: f.roundtrip ? 'Roundtrip' : (f.export ? 'Export' : 'Import'),
        imp: f.import ? 'Yes' : 'No',
        exp: f.export ? 'Yes' : 'No',
        rt: f.roundtrip ? 'Yes' : 'No',
        notes: f.limitations || '',
        search: `${f.format} ${f.limitations || ''}`.toLowerCase()
      }));
    }
    return [];
  }

  function populateFilters(rows) {
    const families = Array.from(new Set(rows.map((r) => r.family))).sort();
    const statuses = Array.from(new Set(rows.map((r) => r.status))).sort();
    familySelect.innerHTML = `<option value="">${LABELS.allFamilies}</option>` +
      families.map((f) => `<option value="${escapeHtml(f)}">${escapeHtml(f)}</option>`).join('');
    statusSelect.innerHTML = `<option value="">${LABELS.allStatuses}</option>` +
      statuses.map((s) => `<option value="${escapeHtml(s)}">${escapeHtml(s)}</option>`).join('');
  }

  function renderTable(kind) {
    const q = (searchInput.value || '').trim().toLowerCase();
    const fam = familySelect.value;
    const st = statusSelect.value;

    const filtered = currentRows.filter((r) => {
      if (fam && r.family !== fam) return false;
      if (st && r.status !== st) return false;
      if (q && !r.search.includes(q)) return false;
      return true;
    });

    summaryEl.textContent = `${LABELS.showing} ${filtered.length} ${LABELS.of} ${currentRows.length} ${LABELS.items}`;
    const cols = LABELS.cols[kind] || [];
    headEl.innerHTML = `<tr>${cols.map((c) => `<th>${escapeHtml(c)}</th>`).join('')}</tr>`;

    const slice = filtered.slice(0, 250);
    bodyEl.innerHTML = slice.map((r) => {
      const nameCell = r.href
        ? `<a href="${escapeHtml(r.href)}"><code class="code-inline">${escapeHtml(r.name)}</code></a>`
        : `<code class="code-inline">${escapeHtml(r.name)}</code>`;
      if (kind === 'dax') {
        return `<tr><td>${nameCell}</td><td>${escapeHtml(r.family)}</td><td>${escapeHtml(r.returnType)}</td><td><code class="code-inline">${escapeHtml(r.status)}</code></td><td><code class="code-inline">${escapeHtml(r.sig)}</code></td></tr>`;
      }
      if (kind === 'm') {
        return `<tr><td>${nameCell}</td><td>${escapeHtml(r.family)}</td><td>${escapeHtml(r.returnType)}</td><td><code class="code-inline">${escapeHtml(r.impl)}</code></td><td><code class="code-inline">${escapeHtml(r.status)}</code></td></tr>`;
      }
      if (kind === 'etl') {
        return `<tr><td>${nameCell}</td><td>${escapeHtml(r.family)}</td><td>${escapeHtml(r.engine)}</td><td>${escapeHtml(r.ui)}</td><td>${escapeHtml(r.notes)}</td></tr>`;
      }
      if (kind === 'visuals') {
        return `<tr><td>${nameCell}</td><td><code class="code-inline">${escapeHtml(r.wire)}</code></td><td>${escapeHtml(r.family)}</td><td>${escapeHtml(r.reqs)}</td></tr>`;
      }
      if (kind === 'cli' || kind === 'mcp' || kind === 'errors') {
        return `<tr><td>${escapeHtml(r.family)}</td><td>${nameCell}</td>${kind === 'mcp' ? `<td><code class="code-inline">${escapeHtml(r.status)}</code></td>` : ''}<td>${escapeHtml(r.desc)}</td></tr>`;
      }
      if (kind === 'formats') {
        return `<tr><td>${nameCell}</td><td>${escapeHtml(r.imp)}</td><td>${escapeHtml(r.exp)}</td><td>${escapeHtml(r.rt)}</td><td>${escapeHtml(r.notes)}</td></tr>`;
      }
      return '';
    }).join('');
  }

  const FILE_MAP = {
    dax: 'ravel-functions.json',
    m: 'm-functions.json',
    etl: 'etl-operations.json',
    visuals: 'visualizations.json',
    cli: 'cli-commands.json',
    mcp: 'mcp-tools.json',
    errors: 'error-codes.json',
    formats: 'format-compatibility.json'
  };

  async function loadCatalog(kind) {
    summaryEl.textContent = LABELS.loading;
    try {
      if (!cache[kind]) {
        const res = await fetch(dataBase + FILE_MAP[kind]);
        if (!res.ok) throw new Error(res.statusText);
        cache[kind] = normalizeCatalog(kind, await res.json());
      }
      currentRows = cache[kind];
      populateFilters(currentRows);
      renderTable(kind);
    } catch (e) {
      summaryEl.textContent = LABELS.error;
    }
  }

  catalogSelect.addEventListener('change', () => loadCatalog(catalogSelect.value));
  searchInput.addEventListener('input', () => renderTable(catalogSelect.value));
  familySelect.addEventListener('change', () => renderTable(catalogSelect.value));
  statusSelect.addEventListener('change', () => renderTable(catalogSelect.value));

  loadCatalog(catalogSelect.value);
})();
