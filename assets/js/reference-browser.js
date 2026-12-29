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
      yes: 'Yes',
      no: 'No',
      partial: 'Partial',
      cols: {
        dax: ['Name', 'Family', 'Return Type', 'Availability', 'Signature'],
        m: ['Name', 'Family', 'Return Type', 'Availability', 'Compatibility'],
        etl: ['Operation', 'Category', 'Engine', 'macOS UI', 'Notes'],
        visuals: ['Visual', 'ID', 'Category', 'Measures / Dims'],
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
      yes: 'Sí',
      no: 'No',
      partial: 'Parcial',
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

  function yesNo(value) {
    if (value === true) return LABELS.yes;
    if (value === 'partial') return LABELS.partial;
    return value ? LABELS.yes : LABELS.no;
  }

  function docSlug(name) {
    return String(name || '')
      .toLowerCase()
      .replace(/^#/, 'hash-')
      .replace(/\./g, '-')
      .replace(/[^a-z0-9-]/g, '-')
      .replace(/-+/g, '-');
  }

  const cache = {};
  let currentRows = [];

  function escapeHtml(s) {
    return String(s ?? '').replace(/[&<>"']/g, (c) => ({
      '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
    }[c]));
  }

  function bounds(obj) {
    if (!obj) return '0+';
    const min = obj.min ?? 0;
    const max = obj.max === null || obj.max === undefined ? '∞' : obj.max;
    return min === max ? String(min) : `${min}-${max}`;
  }

  function normalizeCatalog(kind, json) {
    if (kind === 'dax') {
      return (json.functions || []).map((f) => ({
        name: f.name,
        family: f.family || 'Other',
        status: availabilityLabel(f.compatibility_status || 'UNVERIFIED'),
        returnType: f.return_type || 'Any',
        sig: f.signature || '',
        href: docsBase + 'ravel/functions/' + (f.slug || docSlug(f.name)) + '/',
        search: `${f.name} ${f.family} ${f.signature} ${f.compatibility_status} ${availabilityLabel(f.compatibility_status)} ${f.return_type}`.toLowerCase()
      }));
    }
    if (kind === 'm') {
      return (json.functions || []).map((f) => ({
        name: f.name,
        family: f.family || 'Other',
        status: availabilityLabel(f.compatibility_status || 'PARTIAL'),
        impl: availabilityLabel(f.implementation_status || 'implemented'),
        returnType: f.return_type || 'any',
        href: docsBase + 'etl/functions/' + docSlug(f.name) + '/',
        search: `${f.name} ${f.family} ${f.implementation_status} ${f.compatibility_status}`.toLowerCase()
      }));
    }
    if (kind === 'etl') {
      return (json.operations || []).map((o) => ({
        name: o.variant || o.id,
        family: o.category || 'Transform',
        status: o.exposure && o.exposure.macos_ui ? 'UI + engine' : 'Engine / automation',
        engine: o.execution_backend || 'DataFusion / Arrow',
        ui: o.exposure && o.exposure.macos_ui ? LABELS.yes : LABELS.no,
        notes: (lang === 'es' ? o.doc_es : o.doc_en) || o.notes || '',
        search: `${o.id} ${o.variant} ${o.category} ${o.execution_backend || ''}`.toLowerCase()
      }));
    }
    if (kind === 'visuals') {
      return (json.visualizations || []).map((v) => {
        const display = typeof v.display_name === 'object' && v.display_name
          ? (v.display_name[lang] || v.display_name.en)
          : (v.display_name || v.wire_name);
        const slug = v.slug || v.wire_name || v.kind;
        return {
          name: display,
          family: v.is_static ? 'Static chrome' : (v.is_categorical ? 'Categorical' : 'Scalar / KPI'),
          status: v.is_queryable ? 'Queryable' : 'Static',
          wire: v.wire_name || v.slug || v.kind,
          reqs: `M: ${bounds(v.measures)} | D: ${bounds(v.dimension_columns)}`,
          href: docsBase + 'decode-bi/visualizations/' + slug + '/',
          search: `${v.wire_name || ''} ${slug} ${display} ${v.category || ''}`.toLowerCase()
        };
      });
    }
    if (kind === 'cli') {
      const rows = [];
      (json.binaries || []).forEach((b) => {
        const binaryName = b.name || b.binary || b.package || '';
        if (binaryName === 'obid') return;
        (b.commands || []).forEach((c) => {
          rows.push({
            name: c.syntax || c.id || c.name || binaryName,
            family: binaryName,
            status: c.effect || 'CLI',
            desc: c.description || '',
            search: `${binaryName} ${c.id || ''} ${c.syntax || ''} ${c.description || ''}`.toLowerCase()
          });
        });
      });
      return rows;
    }
    if (kind === 'mcp') {
      const rows = [];
      (json.servers || []).forEach((s) => {
        const serverName = s.name || s.server || '';
        if (serverName.startsWith('obid')) return;
        (s.tools || []).forEach((t) => {
          rows.push({
            name: t.name,
            family: serverName,
            status: t.access || 'read',
            desc: t.description || '',
            search: `${serverName} ${t.name} ${t.description || ''}`.toLowerCase()
          });
        });
      });
      return rows;
    }
    if (kind === 'errors') {
      const rows = [];
      const evalKind = json.ravel_eval_error_kind;
      if (evalKind && Array.isArray(evalKind.variants)) {
        evalKind.variants.forEach((e) => rows.push({
          name: e.variant, family: 'Ravel EvalError', status: 'EvalError', desc: e.description || '',
          search: `ravel eval ${e.variant} ${e.description || ''}`.toLowerCase()
        }));
      }
      const modelKind = json.ravel_model_error_kind;
      if (modelKind && Array.isArray(modelKind.variants)) {
        modelKind.variants.forEach((e) => rows.push({
          name: e.variant, family: 'Ravel ModelError', status: 'ModelError', desc: e.description || '',
          search: `ravel model ${e.variant} ${e.description || ''}`.toLowerCase()
        }));
      }
      (json.prisma_cli_exit_codes || []).forEach((e) => rows.push({
        name: `${e.code} (${e.symbol || 'exit'})`, family: 'CLI exit code', status: 'CLI', desc: e.meaning || '',
        search: `cli exit ${e.code} ${e.meaning || ''}`.toLowerCase()
      }));
      (json.prisma_mcp_json_rpc_errors || []).forEach((e) => rows.push({
        name: `${e.code} (${e.symbol || 'error'})`, family: 'MCP JSON-RPC', status: 'MCP', desc: e.meaning || '',
        search: `mcp ${e.code} ${e.meaning || ''}`.toLowerCase()
      }));
      return rows;
    }
    if (kind === 'formats') {
      return (json.formats || []).map((f) => ({
        name: f.name || (f.extensions && f.extensions.join(', ')) || f.id,
        family: f.category || 'Format',
        status: f.roundtrip && f.roundtrip.supported ? 'Roundtrip' : (f.export && f.export.supported ? 'Export' : 'Import'),
        imp: yesNo(f.import && f.import.supported),
        exp: yesNo(f.export && f.export.supported),
        rt: yesNo(f.roundtrip && f.roundtrip.supported),
        notes: (f.limitations || []).join(' '),
        search: `${f.name || ''} ${f.id || ''} ${(f.limitations || []).join(' ')}`.toLowerCase()
      }));
    }
    return [];
  }

  function populateFilters(rows) {
    const families = Array.from(new Set(rows.map((r) => r.family))).filter(Boolean).sort();
    const statuses = Array.from(new Set(rows.map((r) => r.status))).filter(Boolean).sort();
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
    headEl.innerHTML = `<tr>${cols.map((c) => `<th scope="col">${escapeHtml(c)}</th>`).join('')}</tr>`;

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
