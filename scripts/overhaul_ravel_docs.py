#!/usr/bin/env python3
"""
Overhaul all 704 Ravel DAX function reference Markdown pages (352 EN + 352 ES)
from the verbose 25-H2 layout into a compact, developer-grade reference layout
(inspired by MDN / DAX Guide / Rust docs).

- Eliminates the towering stack of 25 H2 headings.
- Adds compact metadata badges (Category, Return Type, Support Status, Version).
- Uses clean key-value HTML tables for signature/parameters and behavior semantics.
- Upgrades core DAX functions with rich, realistic multi-line examples.
- Hides duplicate syntax-only placeholder examples cleanly.
- Collapses internal source/test references inside <details>.
"""

from __future__ import annotations

import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS_ROOT = ROOT / "starlight-docs" / "src" / "content" / "docs"

SECTION_RE = re.compile(r"^##\s+(\d+)\.\s+(.+?)\s*$", re.MULTILINE)

# Curated rich examples for high-traffic DAX functions (EN + ES labels)
CURATED_EXAMPLES = {
    "IF": {
        "en": [
            (
                "Basic threshold check",
                'Margin Tier =\nIF([Margin %] >= 0.30, "High", "Standard")',
                "Margin % = 0.34",
                '"High"',
                "Returns \"High\" when the margin is at least 30%; otherwise returns \"Standard\".",
            ),
            (
                "Inventory reorder alert",
                'Stock Status =\nIF([OnHand] < [ReorderPoint], "Reorder", "OK")',
                "OnHand = 12, ReorderPoint = 25",
                '"Reorder"',
                "Because IF is lazy, only the selected branch is evaluated — safe to place expensive or guarded expressions in branches.",
            ),
            (
                "Multi-branch classification (nested IF)",
                'Deal Size =\nIF(\n    [Amount] >= 100000, "Enterprise",\n    IF([Amount] >= 25000, "Mid-Market", "SMB")\n)',
                "Amount = 42000",
                '"Mid-Market"',
                "For three or more discrete branches, SWITCH(TRUE(), ...) is often easier to read.",
            ),
        ],
        "es": [
            (
                "Clasificación por umbral",
                'Nivel Margen =\nIF([Margen %] >= 0.30, "Alto", "Estándar")',
                "Margen % = 0.34",
                '"Alto"',
                "Devuelve \"Alto\" cuando el margen es al menos 30%; en caso contrario devuelve \"Estándar\".",
            ),
            (
                "Alerta de reposición de inventario",
                'Estado Stock =\nIF([OnHand] < [ReorderPoint], "Reponer", "OK")',
                "OnHand = 12, ReorderPoint = 25",
                '"Reponer"',
                "Como IF evalúa de forma perezosa, solo se calcula la rama elegida.",
            ),
            (
                "Clasificación en varios tramos (IF anidado)",
                'Tamaño Deal =\nIF(\n    [Monto] >= 100000, "Enterprise",\n    IF([Monto] >= 25000, "Mid-Market", "SMB")\n)',
                "Monto = 42000",
                '"Mid-Market"',
                "Para tres o más ramas discretas, SWITCH(TRUE(), ...) suele ser más legible.",
            ),
        ],
    },
    "CALCULATE": {
        "en": [
            (
                "Filter override on a single measure",
                'West Region Sales =\nCALCULATE(\n    SUM(FactSales[Amount]),\n    DimStore[Region] = "West"\n)',
                "FactSales filtered by any active slicer",
                "Sum of Amount restricted to West region",
                "Replaces any existing filter on DimStore[Region] while preserving other active filters.",
            ),
            (
                "Share of total revenue",
                'Revenue Share % =\nDIVIDE(\n    SUM(FactSales[Amount]),\n    CALCULATE(SUM(FactSales[Amount]), ALL(DimProduct))\n)',
                "Active filter on DimProduct[Category]",
                "Category revenue / all-product revenue",
                "ALL(DimProduct) removes product filters inside CALCULATE to compute the denominator.",
            ),
        ],
        "es": [
            (
                "Filtro sobre una medida",
                'Ventas Oeste =\nCALCULATE(\n    SUM(FactSales[Amount]),\n    DimStore[Region] = "West"\n)',
                "FactSales con cualquier segmentador activo",
                "Suma de Amount solo para la región West",
                "Reemplaza filtros previos sobre DimStore[Region] conservando los demás filtros activos.",
            ),
            (
                "Participación sobre el total",
                'Participación % =\nDIVIDE(\n    SUM(FactSales[Amount]),\n    CALCULATE(SUM(FactSales[Amount]), ALL(DimProduct))\n)',
                "Filtro activo en DimProduct[Category]",
                "Ingresos de la categoría / total productos",
                "ALL(DimProduct) elimina los filtros de producto dentro de CALCULATE para calcular el denominador.",
            ),
        ],
    },
    "SWITCH": {
        "en": [
            (
                "Value matching",
                'Quarter Label =\nSWITCH(\n    [QuarterNum],\n    1, "Q1",\n    2, "Q2",\n    3, "Q3",\n    4, "Q4",\n    "Unknown"\n)',
                "QuarterNum = 3",
                '"Q3"',
                "Clean replacement for nested IF statements when comparing one expression against constants.",
            ),
            (
                "Conditional ranges with SWITCH(TRUE(), ...)",
                'SLA Band =\nSWITCH(\n    TRUE(),\n    [SLA %] >= 0.95, "On Target",\n    [SLA %] >= 0.85, "At Risk",\n    "Breached"\n)',
                "SLA % = 0.89",
                '"At Risk"',
                "Evaluates conditions top-to-bottom and returns the first match.",
            ),
        ],
        "es": [
            (
                "Coincidencia por valor",
                'Trimestre =\nSWITCH(\n    [QuarterNum],\n    1, "T1",\n    2, "T2",\n    3, "T3",\n    4, "T4",\n    "Otro"\n)',
                "QuarterNum = 3",
                '"T3"',
                "Reemplaza IF anidados al comparar una misma expresión frente a valores constantes.",
            ),
            (
                "Rangos condicionales con SWITCH(TRUE(), ...)",
                'Estado SLA =\nSWITCH(\n    TRUE(),\n    [SLA %] >= 0.95, "En meta",\n    [SLA %] >= 0.85, "En riesgo",\n    "Incumplido"\n)',
                "SLA % = 0.89",
                '"En riesgo"',
                "Evalúa las condiciones de arriba hacia abajo y devuelve la primera coincidencia.",
            ),
        ],
    },
    "DIVIDE": {
        "en": [
            (
                "Safe ratio without divide-by-zero errors",
                "Gross Margin % =\nDIVIDE([Gross Profit], [Revenue], 0)",
                "Gross Profit = 240, Revenue = 800",
                "0.30",
                "Returns the alternate result (0) instead of throwing an error when Revenue is 0 or BLANK.",
            ),
        ],
        "es": [
            (
                "División segura sin error por cero",
                "Margen Bruto % =\nDIVIDE([Utilidad Bruta], [Ingresos], 0)",
                "Utilidad Bruta = 240, Ingresos = 800",
                "0.30",
                "Devuelve el resultado alternativo (0) en lugar de lanzar un error si el denominador es 0 o BLANK.",
            ),
        ],
    },
    "SUMX": {
        "en": [
            (
                "Row-by-row extended revenue",
                "Total Revenue =\nSUMX(FactSales, FactSales[Quantity] * FactSales[UnitPrice])",
                "FactSales (Quantity, UnitPrice)",
                "Sum of Quantity * UnitPrice across visible rows",
                "Evaluates the expression in row context for every row of FactSales, then sums the results.",
            ),
        ],
        "es": [
            (
                "Ingresos calculados fila por fila",
                "Ingresos Totales =\nSUMX(FactSales, FactSales[Quantity] * FactSales[UnitPrice])",
                "FactSales (Quantity, UnitPrice)",
                "Suma de Quantity * UnitPrice en las filas visibles",
                "Evalúa la expresión en contexto de fila para cada registro de FactSales y luego suma el resultado.",
            ),
        ],
    },
    "COALESCE": {
        "en": [
            (
                "Fallback to zero when BLANK",
                "Orders Safe =\nCOALESCE([Total Orders], 0)",
                "Total Orders = BLANK()",
                "0",
                "Returns the first non-BLANK expression from left to right.",
            ),
        ],
        "es": [
            (
                "Valor por defecto ante BLANK",
                "Pedidos Seguro =\nCOALESCE([Total Pedidos], 0)",
                "Total Pedidos = BLANK()",
                "0",
                "Devuelve la primera expresión que no sea BLANK de izquierda a derecha.",
            ),
        ],
    },
}


def strip_frontmatter(text: str) -> tuple[dict[str, str], str]:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not m:
        return {}, text
    fm_raw = m.group(1)
    body = text[m.end():]
    fm = {}
    for line in fm_raw.splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip().strip('"')
    return fm, body


def parse_sections(body: str) -> dict[int, str]:
    matches = list(SECTION_RE.finditer(body))
    sections: dict[int, str] = {}
    for i, m in enumerate(matches):
        num = int(m.group(1))
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(body)
        sections[num] = body[start:end].strip()
    return sections


def extract_code(text: str) -> str:
    m = re.search(r"```(?:dax)?\s*\n(.*?)\n```", text, re.DOTALL)
    return m.group(1).strip() if m else text.strip().strip("`")


def badge_class(status_text: str) -> str:
    if "SUPPORTED_VERIFIED" in status_text:
        return "fn-badge fn-badge--verified"
    if "KNOWN_DIVERGENCE" in status_text or "PARTIAL" in status_text:
        return "fn-badge fn-badge--warn"
    return "fn-badge fn-badge--local"


def clean_inline(text: str) -> str:
    return html.escape(text.replace("`", "").strip())


def format_status_short(status_text: str) -> tuple[str, str]:
    m_sup = re.search(r"`([A-Z_]+)`", status_text)
    m_imp = re.search(r"Implementation status:\s*`([^`]+)`|Estado de implementación:\s*`([^`]+)`|Estado de implementacion:\s*`([^`]+)`", status_text)
    sup = m_sup.group(1) if m_sup else status_text.strip("` ")
    imp = ""
    if m_imp:
        imp = next((g for g in m_imp.groups() if g), "")
    return sup, imp


def transform_file(path: Path, lang: str) -> bool:
    raw = path.read_text(encoding="utf-8")
    fm, body = strip_frontmatter(raw)
    if "## 1. Name" not in body and "## 1. Nombre" not in body:
        return False

    sec = parse_sections(body)
    title = fm.get("title", path.stem.upper())
    desc = sec.get(3, fm.get("description", "")).strip()
    category = sec.get(2, "").strip()
    syntax = extract_code(sec.get(4, ""))
    params = sec.get(5, "—").strip()
    opt_params = sec.get(6, "—").strip()
    supported_types = sec.get(7, "—").strip()
    return_type = sec.get(8, "—").strip()
    eval_sem = sec.get(9, "").strip()
    blank_beh = sec.get(10, "").strip()
    null_beh = sec.get(11, "").strip()
    type_conv = sec.get(12, "").strip()
    err_beh = sec.get(13, "").strip()
    ctx_beh = sec.get(14, "").strip()
    restrictions = sec.get(15, "").strip()
    basic_ex = extract_code(sec.get(16, ""))
    pract_ex = extract_code(sec.get(17, ""))
    input_data = sec.get(18, "").strip().strip("`")
    expected_res = sec.get(19, "").strip().strip("`")
    edge_cases = sec.get(20, "").strip()
    diffs = sec.get(21, "").strip()
    related = sec.get(22, "").strip()
    status_raw = sec.get(23, "").strip()
    version = sec.get(24, "").strip().strip("`")
    refs = sec.get(25, "").strip()

    sup_status, imp_status = format_status_short(status_raw)
    b_cls = badge_class(sup_status)

    is_es = lang == "es"
    L = {
        "cat": "Categoría" if is_es else "Category",
        "ret": "Retorno" if is_es else "Returns",
        "since": "Desde" if is_es else "Since",
        "syntax": "Sintaxis" if is_es else "Syntax",
        "spec": "Especificación" if is_es else "Specification",
        "params": "Parámetros" if is_es else "Parameters",
        "opt_params": "Opcionales" if is_es else "Optional",
        "types": "Tipos admitidos" if is_es else "Input types",
        "ret_type": "Tipo de retorno" if is_es else "Return type",
        "status": "Estado" if is_es else "Status",
        "examples": "Ejemplos" if is_es else "Examples",
        "input": "Entrada" if is_es else "Input",
        "result": "Resultado esperado" if is_es else "Expected result",
        "basic_ex": "Ejemplo básico" if is_es else "Basic example",
        "pract_ex": "Ejemplo práctico" if is_es else "Practical example",
        "behavior": "Comportamiento y semántica" if is_es else "Behavior & semantics",
        "eval": "Evaluación" if is_es else "Evaluation",
        "blank": "Con BLANK" if is_es else "BLANK handling",
        "nulls": "Nulos y vacíos" if is_es else "Null & empty",
        "conv": "Conversiones" if is_es else "Type coercion",
        "errors": "Errores" if is_es else "Errors",
        "context": "Contexto" if is_es else "Filter / row context",
        "limits": "Límites del motor" if is_es else "Engine limits",
        "edge": "Casos límite" if is_es else "Edge cases",
        "compat": "Compatibilidad DAX" if is_es else "DAX compatibility",
        "related": "Funciones relacionadas" if is_es else "Related functions",
        "refs": "Referencias internas de implementación y pruebas" if is_es else "Internal implementation & test references",
        "none_ex": "Esta función no tiene aún un ejemplo ampliado registrado. Consulta la sintaxis anterior y los tests de Ravel." if is_es else "No extended example is registered yet for this function. Refer to the syntax signature above and the Ravel test suite.",
    }

    safe_desc = desc.replace('"', '\\"')
    lines: list[str] = [
        "---",
        f'title: "{title}"',
        f'description: "{safe_desc}"',
        "sidebar:",
        f'  label: "{title}"',
        "---",
        "",
        f'<p class="fn-lead">{html.escape(desc)}</p>',
        "",
        '<div class="fn-badges">',
        f'  <span class="fn-badge"><strong>{L["cat"]}:</strong> {clean_inline(category)}</span>',
        f'  <span class="fn-badge"><strong>{L["ret"]}:</strong> {clean_inline(return_type)}</span>',
        f'  <span class="{b_cls}">{clean_inline(sup_status)}</span>',
    ]
    if version:
        lines.append(f'  <span class="fn-badge"><strong>{L["since"]}:</strong> {clean_inline(version)}</span>')
    lines += [
        "</div>",
        "",
        f'## {L["syntax"]}',
        "",
        "```dax",
        syntax,
        "```",
        "",
        f'<table class="fn-kv-table"><tbody>',
        f'  <tr><th>{L["params"]}</th><td>{clean_inline(params)}</td></tr>',
        f'  <tr><th>{L["opt_params"]}</th><td>{clean_inline(opt_params)}</td></tr>',
        f'  <tr><th>{L["types"]}</th><td>{clean_inline(supported_types)}</td></tr>',
        f'  <tr><th>{L["ret_type"]}</th><td>{clean_inline(return_type)}</td></tr>',
        f'  <tr><th>{L["status"]}</th><td><code>{clean_inline(sup_status)}</code>' + (f' ({clean_inline(imp_status)})' if imp_status else "") + "</td></tr>",
        "</tbody></table>",
        "",
        f'## {L["examples"]}',
        "",
    ]

    curated = CURATED_EXAMPLES.get(title.upper(), {}).get(lang)
    if curated:
        for heading, code, inp, res, note in curated:
            lines += [
                f"### {heading}",
                "",
                "```dax",
                code,
                "```",
                "",
                '<div class="fn-io-grid">',
                f'  <div class="fn-io-box"><span class="fn-io-label">{L["input"]}</span><code>{html.escape(inp)}</code></div>',
                f'  <div class="fn-io-box"><span class="fn-io-label">{L["result"]}</span><code>{html.escape(res)}</code></div>',
                "</div>",
                "",
                note,
                "",
            ]
    else:
        has_real_basic = basic_ex and basic_ex != syntax
        has_real_pract = pract_ex and pract_ex != syntax and pract_ex != basic_ex
        if has_real_basic:
            lines += [
                f'### {L["basic_ex"]}',
                "",
                "```dax",
                basic_ex,
                "```",
                "",
            ]
            if input_data or expected_res:
                lines += ['<div class="fn-io-grid">']
                if input_data:
                    lines.append(f'  <div class="fn-io-box"><span class="fn-io-label">{L["input"]}</span><code>{html.escape(input_data)}</code></div>')
                if expected_res:
                    lines.append(f'  <div class="fn-io-box"><span class="fn-io-label">{L["result"]}</span><code>{html.escape(expected_res)}</code></div>')
                lines += ["</div>", ""]
        if has_real_pract:
            lines += [
                f'### {L["pract_ex"]}',
                "",
                "```dax",
                pract_ex,
                "```",
                "",
            ]
        if not has_real_basic and not has_real_pract:
            lines += [L["none_ex"], ""]

    lines += [
        f'## {L["behavior"]}',
        "",
        '<table class="fn-kv-table"><tbody>',
    ]
    if eval_sem and eval_sem != desc:
        lines.append(f'  <tr><th>{L["eval"]}</th><td>{html.escape(eval_sem)}</td></tr>')
    lines += [
        f'  <tr><th>{L["blank"]}</th><td>{html.escape(blank_beh)}</td></tr>',
        f'  <tr><th>{L["nulls"]}</th><td>{html.escape(null_beh)}</td></tr>',
        f'  <tr><th>{L["conv"]}</th><td>{html.escape(type_conv)}</td></tr>',
        f'  <tr><th>{L["errors"]}</th><td>{html.escape(err_beh)}</td></tr>',
        f'  <tr><th>{L["context"]}</th><td>{html.escape(ctx_beh)}</td></tr>',
        f'  <tr><th>{L["limits"]}</th><td>{html.escape(restrictions)}</td></tr>',
    ]
    if edge_cases and "See Ravel unit" not in edge_cases and "Consultar las pruebas" not in edge_cases:
        lines.append(f'  <tr><th>{L["edge"]}</th><td>{html.escape(edge_cases)}</td></tr>')
    lines.append(f'  <tr><th>{L["compat"]}</th><td>{html.escape(diffs)}</td></tr>')
    lines += [
        "</tbody></table>",
        "",
    ]

    if related and related.lower() not in ("none", "ninguna"):
        lines += [
            f'## {L["related"]}',
            "",
            related,
            "",
        ]

    if refs:
        lines += [
            '<details class="fn-refs">',
            f'<summary>{L["refs"]}</summary>',
            "",
            refs,
            "",
            "</details>",
            "",
        ]

    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    return True


def main() -> None:
    updated = 0
    for lang in ("en", "es"):
        fn_dir = DOCS_ROOT / lang / "ravel" / "functions"
        for md in sorted(fn_dir.glob("*.md")):
            if md.name == "index.md":
                continue
            if transform_file(md, lang):
                updated += 1
    print(f"Overhauled {updated} Ravel function reference pages.")


if __name__ == "__main__":
    main()
