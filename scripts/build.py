#!/usr/bin/env python3
"""
Inricate Static Site Generator (Zero external dependencies).

Builds all English and Spanish pages from content/ fragments and content/apps.json,
ensuring unified global navigation, product sub-navigation, footers, SEO metadata,
and sitemap.xml across the entire site.
"""

from __future__ import annotations

import copy
import hashlib
import html
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT_DIR = ROOT / "content"
PAGES_DIR = CONTENT_DIR / "pages"
BASE_URL = os.environ.get("SITE_BASE_URL", "https://inricate.xyz").rstrip("/")
TODAY = "2026-12-29"

UI = {
    "en": {
        "skip": "Skip to content",
        "nav_label": "Primary navigation",
        "menu_toggle": "Toggle navigation menu",
        "nav": [
            ("home", "Home", ""),
            ("apps", "Applications", "#products-heading"),
            ("company", "Company", "company/"),
            ("docs", "Docs", "docs/"),
            ("support", "Support", "support/"),
        ],
        "lang_switch_code": "ES",
        "lang_switch_label": "ES: Cambiar idioma a Español",
        "subnav": [
            ("overview", "Overview", ""),
            ("docs", "Docs", "docs/"),
            ("support", "Support", "support/"),
            ("privacy", "Privacy", "privacy/"),
        ],
        "footer_studio": "Independent desktop software for Mac and iPad, built for privacy and everyday clarity.",
        "footer_products": "Products",
        "footer_company": "Company",
        "footer_about": "About Inricate",
        "footer_legal": "Legal & Privacy",
        "footer_resources": "Resources",
        "footer_docs": "Documentation",
        "footer_support": "Support Center",
        "footer_privacy": "Privacy",
        "footer_back_home": "Back to Inricate",
        "footer_lang": "Español",
        "footer_note": "No tracking cookies. Static site hosted on Cloudflare Pages.",
        "lightbox_close": "Close",
        "og_locale": "en_US",
        "og_locale_alt": "es_ES",
    },
    "es": {
        "skip": "Ir al contenido",
        "nav_label": "Navegación principal",
        "menu_toggle": "Abrir menú de navegación",
        "nav": [
            ("home", "Inicio", "es/"),
            ("apps", "Aplicaciones", "es/#products-heading"),
            ("company", "Empresa", "es/company/"),
            ("docs", "Documentación", "es/docs/"),
            ("support", "Soporte", "es/support/"),
        ],
        "lang_switch_code": "EN",
        "lang_switch_label": "EN: Switch language to English",
        "subnav": [
            ("overview", "Descripción", ""),
            ("docs", "Documentación", "docs/"),
            ("support", "Soporte", "support/"),
            ("privacy", "Privacidad", "privacy/"),
        ],
        "footer_studio": "Software independiente de escritorio para Mac e iPad, diseñado con privacidad y claridad.",
        "footer_products": "Productos",
        "footer_company": "Empresa",
        "footer_about": "Acerca de Inricate",
        "footer_legal": "Avisos legales y privacidad",
        "footer_resources": "Recursos",
        "footer_docs": "Documentación",
        "footer_support": "Centro de soporte",
        "footer_privacy": "Privacidad",
        "footer_back_home": "Volver a Inricate",
        "footer_lang": "English (US)",
        "footer_note": "Sin cookies de seguimiento. Sitio estático alojado en Cloudflare Pages.",
        "lightbox_close": "Cerrar",
        "og_locale": "es_ES",
        "og_locale_alt": "en_US",
    },
}

STRATA_BLURBS = {
    "bi-studio": {
        "en": (
            "data analysis and executive reports on your Mac.",
            "Your spreadsheets and databases stay on your device.",
        ),
        "es": (
            "análisis de datos e informes ejecutivos en tu Mac.",
            "Tus hojas de cálculo y bases de datos se quedan siempre en tu equipo.",
        ),
    },
    "cadecode": {
        "en": (
            "2D technical drawings on Mac and iPad.",
            "Professional DXF compatibility with a one-time license target.",
        ),
        "es": (
            "planos técnicos 2D en Mac e iPad.",
            "Compatibilidad DXF profesional sin suscripciones mensuales.",
        ),
    },
    "archivum": {
        "en": (
            "project-focused file management for Mac.",
            "Tabs, split panes, and fast keyboard navigation.",
        ),
        "es": (
            "gestión de archivos por proyecto para Mac.",
            "Pestañas, paneles divididos y navegación rápida con teclado.",
        ),
    },
    "dateorigin": {
        "en": (
            "restore the real date of your photos and videos.",
            "Preview changes safely before applying them offline.",
        ),
        "es": (
            "recupera la fecha real de tus fotos y vídeos.",
            "Revisa cada cambio antes de aplicarlo sin conexión.",
        ),
    },
}


def rel_prefix(route: str) -> str:
    """Return relative path prefix from a route (e.g. 'archivum/docs/') to site root."""
    if not route:
        return ""
    depth = len([p for p in route.strip("/").split("/") if p])
    return "../" * depth


def rel_href(from_route: str, target_route: str) -> str:
    """Compute clean relative href from from_route to target_route."""
    prefix = rel_prefix(from_route)
    if target_route == "":
        return prefix or "./"
    if target_route.startswith("#"):
        return (prefix or "./") + target_route
    if "#" in target_route:
        path_part, hash_part = target_route.split("#", 1)
        if path_part == from_route:
            return f"#{hash_part}"
        return f"{prefix}{path_part}#{hash_part}"
    if target_route == from_route:
        return "./"
    return f"{prefix}{target_route}"


def render_subnav(app: dict, lang: str, current_route: str, active_section: str) -> str:
    t = UI[lang]
    prefix = rel_prefix(current_route)
    route_base = app.get("route_base", app["id"])
    app_base = f"es/{route_base}/" if lang == "es" else f"{route_base}/"
    subnav_items = app.get("subnav", {}).get(lang)
    if subnav_items:
        items = [(x["key"], x["label"], x["suffix"]) for x in subnav_items]
    else:
        items = t["subnav"]
    links_html = []
    for key, label, suffix in items:
        if suffix.startswith("EXT:"):
            href = rel_href(current_route, suffix[4:])
        else:
            target = app_base + suffix
            href = rel_href(current_route, target)
        current_attr = ' aria-current="page"' if key == active_section else ""
        links_html.append(
            f'          <li><a href="{href}"{current_attr}>{html.escape(label)}</a></li>'
        )

    return f"""  <nav class="product-subnav" aria-label="{html.escape(app["name"])}">
    <div class="container product-subnav__inner">
      <a class="product-subnav__title" href="{rel_href(current_route, app_base)}">
        <img src="{prefix}{app["icon"]}" alt="" width="20" height="20">
        <span>{html.escape(app["name"])}</span>
      </a>
      <ul class="product-subnav__links">
{chr(10).join(links_html)}
      </ul>
    </div>
  </nav>"""


def asset_v(rel_path: str) -> str:
    """Return short content hash for cache-busting immutable /assets/* responses."""
    p = ROOT / rel_path
    if not p.exists():
        return "1"
    return hashlib.sha256(p.read_bytes()).hexdigest()[:8]


def render_page(meta: dict, body_html: str, apps: list[dict], prod_cfg: dict) -> str:
    lang = meta["lang"]
    route = meta["route"]
    alt_route = meta["alt_route"]
    t = UI[lang]
    prefix = rel_prefix(route)

    en_url = f"{BASE_URL}/{meta['en_route']}"
    es_url = f"{BASE_URL}/{meta['es_route']}"
    canonical_url = f"{BASE_URL}/{route}"

    og_image_rel = (
        meta.get("og_image")
        or "assets/images/bi-studio/06-operational-dashboard-dark.webp"
    )
    og_image_url = f"{BASE_URL}/{og_image_rel}"
    og_image_tag = f'\n  <meta property="og:image" content="{og_image_url}">'

    home_route = "" if lang == "en" else "es/"
    nav_items = []
    for key, label, target in t["nav"]:
        if key == "apps" and route == home_route:
            href = "#products-heading"
        else:
            href = rel_href(route, target)
        current_attr = ' aria-current="page"' if key == meta.get("nav_active") else ""
        nav_items.append(
            f'          <li><a href="{href}"{current_attr}>{html.escape(label)}</a></li>'
        )

    alt_lang = "es" if lang == "en" else "en"
    alt_href = rel_href(route, alt_route)
    home_href = rel_href(route, home_route)
    home_current = ' aria-current="page"' if route == home_route else ""

    subnav_html = ""
    if meta.get("app_id"):
        app = next(a for a in apps if a["id"] == meta["app_id"])
        subnav_html = "\n" + render_subnav(app, lang, route, meta["app_section"])

    product_links = "\n".join(
        f'            <li><a href="{rel_href(route, ("" if lang == "en" else "es/") + a.get("route_base", a["id"]) + "/")}">{html.escape(a["commercialName"])}</a></li>'
        for a in apps
    )

    docs_route = "docs/" if lang == "en" else "es/docs/"
    support_route = "support/" if lang == "en" else "es/support/"
    company_route = "company/" if lang == "en" else "es/company/"
    legal_route = "legal/" if lang == "en" else "es/legal/"

    extra_css = ""
    if meta.get("include_bi_portal_css"):
        extra_css = f'\n  <link rel="stylesheet" href="{prefix}assets/css/bi-portal.css?v={asset_v("assets/css/bi-portal.css")}">'

    extra_head = ""
    json_ld = apply_json_ld(meta, prod_cfg, canonical_url)
    if json_ld:
        extra_head = f'\n  <script type="application/ld+json">{json.dumps(json_ld, ensure_ascii=False)}</script>'

    extra_scripts = ""
    if meta.get("include_catalog_js"):
        extra_scripts += (
            f'\n  <script src="{prefix}assets/js/catalog.js" defer></script>'
        )
    if meta.get("include_reference_browser_js"):
        extra_scripts += (
            f'\n  <script src="{prefix}assets/js/reference-browser.js" defer></script>'
        )

    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(meta["title"])}</title>
  <meta name="description" content="{html.escape(meta["description"])}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="theme-color" content="#f8f8f5">
  <link rel="canonical" href="{canonical_url}">
  <link rel="alternate" hreflang="en" href="{en_url}">
  <link rel="alternate" hreflang="es" href="{es_url}">
  <link rel="alternate" hreflang="x-default" href="{en_url}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Inricate">
  <meta property="og:title" content="{html.escape(meta.get("og_title", meta["title"]))}">
  <meta property="og:description" content="{html.escape(meta.get("og_description", meta["description"]))}">
  <meta property="og:url" content="{canonical_url}">{og_image_tag}
  <meta property="og:locale" content="{t["og_locale"]}">
  <meta property="og:locale:alternate" content="{t["og_locale_alt"]}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(meta.get("og_title", meta["title"]))}">
  <meta name="twitter:description" content="{html.escape(meta.get("og_description", meta["description"]))}">
  <meta name="twitter:image" content="{og_image_url}">
  <link rel="icon" type="image/svg+xml" href="{prefix}assets/icons/favicon.svg?v=2">
  <link rel="apple-touch-icon" href="{prefix}assets/icons/inricate-icon-256.png?v=2">
  <link rel="stylesheet" href="{prefix}assets/css/tokens.css?v={asset_v("assets/css/tokens.css")}">
  <link rel="stylesheet" href="{prefix}assets/css/base.css?v={asset_v("assets/css/base.css")}">
  <link rel="stylesheet" href="{prefix}assets/css/components.css?v={asset_v("assets/css/components.css")}">{extra_css}{extra_head}
</head>
<body>
  <a class="skip-link" href="#main-content">{html.escape(t["skip"])}</a>

  <header class="site-header">
    <div class="container header-inner">
      <a class="brand-link" href="{home_href}"{home_current}>
        <img class="brand-mark" src="{prefix}assets/icons/favicon.svg?v=2" alt="" width="24" height="24">
        <span>Inricate</span>
      </a>

      <button class="nav-toggle" type="button" data-nav-toggle aria-expanded="false" aria-controls="primary-nav" aria-label="{html.escape(t["menu_toggle"])}">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true">
          <line x1="3" y1="6" x2="21" y2="6"></line>
          <line x1="3" y1="12" x2="21" y2="12"></line>
          <line x1="3" y1="18" x2="21" y2="18"></line>
        </svg>
      </button>

      <nav id="primary-nav" class="site-nav" aria-label="{html.escape(t["nav_label"])}">
        <ul class="nav-links">
{chr(10).join(nav_items)}
        </ul>
        <a class="lang-switch" href="{alt_href}" lang="{alt_lang}" hreflang="{alt_lang}" aria-label="{html.escape(t["lang_switch_label"])}">
          <span>{t["lang_switch_code"]}</span>
        </a>
      </nav>
    </div>
  </header>{subnav_html}

  <main id="main-content">
{body_html.rstrip()}
  </main>

  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div>
          <p class="footer-title">Inricate</p>
          <p>{html.escape(t["footer_studio"])}</p>
          <p><a href="mailto:inricate@gmail.com">inricate@gmail.com</a></p>
        </div>

        <div>
          <p class="footer-title">{html.escape(t["footer_products"])}</p>
          <ul class="footer-links">
{product_links}
          </ul>
        </div>

        <div>
          <p class="footer-title">{html.escape(t["footer_company"])}</p>
          <ul class="footer-links">
            <li><a href="{rel_href(route, company_route)}">{html.escape(t["footer_about"])}</a></li>
            <li><a href="{rel_href(route, legal_route)}">{html.escape(t["footer_legal"])}</a></li>
          </ul>
        </div>

        <div>
          <p class="footer-title">{html.escape(t["footer_resources"])}</p>
          <ul class="footer-links">
            <li><a href="{rel_href(route, docs_route)}">{html.escape(t["footer_docs"])}</a></li>
            <li><a href="{rel_href(route, support_route)}">{html.escape(t["footer_support"])}</a></li>
            <li><a href="{alt_href}" lang="{alt_lang}">{html.escape(t["footer_lang"])}</a></li>
          </ul>
        </div>
      </div>

      <div class="footer-bottom">
        <span>&copy; 2026 Inricate.</span>
        <span>{html.escape(t["footer_note"])}</span>
      </div>
    </div>
  </footer>
{extra_scripts}
  <script src="{prefix}assets/js/main.js" defer></script>
</body>
</html>
"""


def render_strata_page(
    meta: dict, body_html: str, apps: list[dict], prod_cfg: dict
) -> str:
    lang = meta["lang"]
    route = meta["route"]
    alt_route = meta["alt_route"]
    t = UI[lang]
    prefix = rel_prefix(route)

    app = next(a for a in apps if a["id"] == meta["app_id"])
    route_base = app.get("route_base", app["id"])
    app_base = f"es/{route_base}/" if lang == "es" else f"{route_base}/"
    active_section = meta.get("app_section", "overview")

    subnav_items = app.get("subnav", {}).get(lang)
    if subnav_items:
        items = [(x["key"], x["label"], x["suffix"]) for x in subnav_items]
    else:
        items = t["subnav"]

    strata_links = []
    for key, label, suffix in items:
        if suffix.startswith("EXT:"):
            href = rel_href(route, suffix[4:])
        else:
            href = rel_href(route, app_base + suffix)
        current_attr = ' aria-current="page"' if key == active_section else ""
        strata_links.append(
            f'          <li><a href="{href}"{current_attr}>{html.escape(label)}</a></li>'
        )

    en_url = f"{BASE_URL}/{meta['en_route']}"
    es_url = f"{BASE_URL}/{meta['es_route']}"
    canonical_url = f"{BASE_URL}/{route}"
    og_image_rel = (
        meta.get("og_image") or "assets/images/bi-studio/01-report-light.webp"
    )
    og_image_url = f"{BASE_URL}/{og_image_rel}"

    home_route = "" if lang == "en" else "es/"
    home_href = rel_href(route, home_route)
    alt_lang = "es" if lang == "en" else "en"
    alt_href = rel_href(route, alt_route)
    support_href = rel_href(route, "support/" if lang == "en" else "es/support/")
    legal_href = rel_href(route, "legal/" if lang == "en" else "es/legal/")

    blurb_main, blurb_sub = STRATA_BLURBS.get(app["id"], {}).get(
        lang,
        (app["summary"][lang], ""),
    )

    other_apps_links = "\n".join(
        f'            <li><a href="{rel_href(route, ("" if lang == "en" else "es/") + a.get("route_base", a["id"]) + "/")}">{html.escape(a["commercialName"])}</a></li>'
        for a in apps
    )

    extra_css = ""
    if meta.get("include_bi_portal_css"):
        extra_css = f'\n  <link rel="stylesheet" href="{prefix}assets/css/bi-portal.css?v={asset_v("assets/css/bi-portal.css")}">'

    extra_scripts = ""
    if meta.get("include_catalog_js"):
        extra_scripts += f'\n  <script src="{prefix}assets/js/catalog.js?v={asset_v("assets/js/catalog.js")}" defer></script>'
    if meta.get("include_reference_browser_js"):
        extra_scripts += f'\n  <script src="{prefix}assets/js/reference-browser.js?v={asset_v("assets/js/reference-browser.js")}" defer></script>'

    extra_head = ""
    json_ld = apply_json_ld(meta, prod_cfg, canonical_url)
    if json_ld:
        extra_head = f'\n  <script type="application/ld+json">{json.dumps(json_ld, ensure_ascii=False)}</script>'

    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(meta["title"])}</title>
  <meta name="description" content="{html.escape(meta["description"])}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="theme-color" content="#18202a">
  <link rel="canonical" href="{canonical_url}">
  <link rel="alternate" hreflang="en" href="{en_url}">
  <link rel="alternate" hreflang="es" href="{es_url}">
  <link rel="alternate" hreflang="x-default" href="{en_url}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Inricate">
  <meta property="og:title" content="{html.escape(meta.get("og_title", meta["title"]))}">
  <meta property="og:description" content="{html.escape(meta.get("og_description", meta["description"]))}">
  <meta property="og:url" content="{canonical_url}">
  <meta property="og:image" content="{og_image_url}">
  <meta property="og:locale" content="{t["og_locale"]}">
  <meta property="og:locale:alternate" content="{t["og_locale_alt"]}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(meta.get("og_title", meta["title"]))}">
  <meta name="twitter:description" content="{html.escape(meta.get("og_description", meta["description"]))}">
  <meta name="twitter:image" content="{og_image_url}">
  <link rel="icon" type="image/svg+xml" href="{prefix}{app["icon"]}">
  <link rel="stylesheet" href="{prefix}assets/css/tokens.css?v={asset_v("assets/css/tokens.css")}">
  <link rel="stylesheet" href="{prefix}assets/css/base.css?v={asset_v("assets/css/base.css")}">
  <link rel="stylesheet" href="{prefix}assets/css/components.css?v={asset_v("assets/css/components.css")}">{extra_css}{extra_head}
  <link rel="stylesheet" href="{prefix}assets/css/strata.css?v={asset_v("assets/css/strata.css")}">
</head>
<body class="layout-strata">
  <a class="skip-link" href="#main-content">{html.escape(t["skip"])}</a>

  <header class="strata-sidebar" id="strata-sidebar">
    <div class="strata-top">
      <a class="strata-brand-back" href="{home_href}" aria-label="{html.escape(t["footer_back_home"])}">
        <img src="{prefix}assets/icons/favicon.svg?v=2" alt="" width="20" height="20">
        <span>Inricate</span>
      </a>
      <div class="strata-top-actions">
        <a class="strata-lang-btn" href="{alt_href}" lang="{alt_lang}" hreflang="{alt_lang}" aria-label="{html.escape(t["lang_switch_label"])}">{t["lang_switch_code"]}</a>
        <button class="strata-menu-toggle" type="button" id="strata-menu-btn" aria-expanded="false" aria-controls="strata-nav-body" aria-label="{html.escape(t["menu_toggle"])}">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true">
            <line x1="3" y1="6" x2="21" y2="6"></line>
            <line x1="3" y1="12" x2="21" y2="12"></line>
            <line x1="3" y1="18" x2="21" y2="18"></line>
          </svg>
        </button>
      </div>
    </div>

    <div class="strata-body" id="strata-nav-body">
      <div class="strata-sidebar__inner">
        <img class="strata-app-icon" src="{prefix}{app["icon"]}" alt="" width="56" height="56">
        <p class="strata-title"><strong>{html.escape(app["name"])}</strong>, {html.escape(blurb_main)}</p>
        <p class="strata-sub">{html.escape(blurb_sub)}</p>
        <nav aria-label="{html.escape(app["name"])}">
          <ul class="strata-nav">
{chr(10).join(strata_links)}
          </ul>
        </nav>
      </div>

      <div class="strata-sidebar__footer">
        <div class="strata-sidebar__links">
          <a href="{support_href}">{html.escape(t["footer_support"])}</a>
          <a href="{legal_href}">{html.escape(t["footer_privacy"])}</a>
          <a href="mailto:inricate@gmail.com">inricate@gmail.com</a>
        </div>
        <div>&copy; 2026 Inricate</div>
      </div>
    </div>
  </header>

  <div class="strata-main">
    <main id="main-content">
{body_html.rstrip()}
    </main>

    <footer class="site-footer">
      <div class="footer-grid">
        <div>
          <p class="footer-title">Inricate</p>
          <p>{html.escape(t["footer_studio"])}</p>
          <p><a href="{home_href}">{html.escape(t["footer_back_home"])}</a></p>
        </div>
        <div>
          <p class="footer-title">{html.escape(t["footer_products"])}</p>
          <ul class="footer-links">
{other_apps_links}
          </ul>
        </div>
        <div>
          <p class="footer-title">{html.escape(t["footer_resources"])}</p>
          <ul class="footer-links">
            <li><a href="{support_href}">{html.escape(t["footer_support"])}</a></li>
            <li><a href="{legal_href}">{html.escape(t["footer_legal"])}</a></li>
            <li><a href="{alt_href}" lang="{alt_lang}">{html.escape(t["footer_lang"])}</a></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        <span>&copy; 2026 Inricate.</span>
        <span>{html.escape(t["footer_note"])}</span>
      </div>
    </footer>
  </div>

  <dialog class="inricate-lightbox" id="inricate-lightbox">
    <div class="inricate-lightbox__head">
      <strong id="inricate-lightbox-title"></strong>
      <button class="inricate-lightbox__close" type="button" id="inricate-lightbox-close">{html.escape(t["lightbox_close"])}</button>
    </div>
    <img id="inricate-lightbox-img" src="" alt="" width="1600" height="1000">
  </dialog>
{extra_scripts}
  <script src="{prefix}assets/js/main.js?v={asset_v("assets/js/main.js")}" defer></script>
</body>
</html>
"""


def build_sitemap(routes_pairs: list[tuple[str, str]]) -> str:
    entries = []
    for en_route, es_route in routes_pairs:
        for loc_route in (en_route, es_route):
            entries.append(
                f"""  <url>
    <loc>{BASE_URL}/{loc_route}</loc>
    <xhtml:link rel="alternate" hreflang="en" href="{BASE_URL}/{en_route}"/>
    <xhtml:link rel="alternate" hreflang="es" href="{BASE_URL}/{es_route}"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE_URL}/{en_route}"/>
    <lastmod>{TODAY}</lastmod>
  </url>"""
            )
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:xhtml="http://www.w3.org/1999/xhtml">
{chr(10).join(entries)}
</urlset>
"""


def store_state(cfg: dict) -> tuple[str, str | None]:
    """Return the normalized store state ('pending' | 'live') and URL."""
    store = cfg.get("store", {})
    status = store.get("status", "pending")
    url = store.get("app_store_url") or None
    if status == "live" and not url:
        raise ValueError(
            "product.config.json: store.status is 'live' but store.app_store_url is empty"
        )
    if status not in ("pending", "live"):
        raise ValueError(f"product.config.json: unsupported store.status {status!r}")
    return status, url


def microsoft_store_state(cfg: dict) -> tuple[str, str | None]:
    """Return the normalized Microsoft Store state ('pending' | 'live') and URL."""
    store = cfg.get("microsoft_store", {})
    status = store.get("status", "pending")
    url = store.get("url") or None
    if status == "live" and not url:
        raise ValueError(
            "product.config.json: microsoft_store.status is 'live' but microsoft_store.url is empty"
        )
    if status not in ("pending", "live"):
        raise ValueError(
            f"product.config.json: unsupported microsoft_store.status {status!r}"
        )
    return status, url


def store_cta_html(cfg: dict, lang: str, store_key: str = "store") -> str:
    if store_key == "microsoft_store":
        status, url = microsoft_store_state(cfg)
        store = cfg["microsoft_store"]
    else:
        status, url = store_state(cfg)
        store = cfg["store"]
    label = store["cta_label"][status][lang]
    if status == "live":
        return (
            f'<a class="btn btn--primary" href="{html.escape(url)}" rel="noopener">'
            f"{html.escape(label)}</a>"
        )
    return f'<span class="btn btn--primary" aria-disabled="true">{html.escape(label)}</span>'


def apply_json_ld(meta: dict, cfg: dict, canonical_url: str) -> dict | None:
    lang = meta["lang"]
    route = meta["route"]
    json_ld = meta.get("json_ld")
    if not json_ld and route in ("", "es/"):
        json_ld = {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "Organization",
                    "name": "Inricate",
                    "url": f"{BASE_URL}/",
                    "logo": f"{BASE_URL}/assets/icons/inricate-icon-256.png",
                    "email": "inricate@gmail.com",
                },
                {
                    "@type": "WebSite",
                    "name": "Inricate",
                    "url": f"{BASE_URL}/",
                    "inLanguage": ["en", "es"],
                },
            ],
        }
    if not json_ld:
        return None

    data = copy.deepcopy(json_ld)
    nodes = data.get("@graph", [data]) if isinstance(data, dict) else []

    def patch(node: dict) -> dict:
        if node.get("@type") == "SoftwareApplication":
            app_id = meta.get("app_id")
            if app_id and cfg.get("id") == app_id:
                node["name"] = cfg["commercial_name"][lang]
                node["softwareVersion"] = (
                    f"{cfg['version']} (build {cfg.get('build', '1')})"
                )
                node["operatingSystem"] = cfg.get(
                    "platform_json_ld", cfg["platform"][lang]
                )
                node["processorRequirements"] = cfg.get(
                    "architecture_json_ld", cfg["architecture"][lang]
                )
                node["inLanguage"] = lang
                node["url"] = canonical_url
                author = node.setdefault(
                    "author", {"@type": "Organization", "name": "Inricate"}
                )
                author["url"] = f"{BASE_URL}/"
                offers = []
                channels = [("store", cfg.get("store", {}))]
                if cfg.get("microsoft_store"):
                    channels.append(("microsoft_store", cfg["microsoft_store"]))
                for key, channel in channels:
                    if key == "store":
                        status, url = store_state(cfg)
                    else:
                        status, url = microsoft_store_state(cfg)
                    if status == "live" and url:
                        offers.append(
                            {
                                "@type": "Offer",
                                "price": f"{channel['price']:.2f}",
                                "priceCurrency": channel["currency"],
                                "url": url,
                                "availability": "https://schema.org/InStock",
                            }
                        )
                if len(offers) == 1:
                    node["offers"] = offers[0]
                elif offers:
                    node["offers"] = offers
                else:
                    node.pop("offers", None)
            else:
                node["url"] = canonical_url
        return node

    data = patch(data) if isinstance(data, dict) else data
    if isinstance(json_ld, dict) and "@graph" in json_ld:
        data["@graph"] = [patch(dict(n)) for n in nodes]
    return data


def apply_product_tokens(text: str, cfg: dict, lang: str) -> str:
    status, app_store_url = store_state(cfg)
    store = cfg["store"]
    ms_status, ms_store_url = microsoft_store_state(cfg)
    ms_store = cfg["microsoft_store"]
    direct = cfg.get("direct_channel", {})
    pricing = cfg.get("pricing", {})
    artifact = cfg.get("release_artifact", {})
    dmg_mb = ""
    if artifact.get("dmg_size_bytes"):
        dmg_mb = f"{artifact['dmg_size_bytes'] / (1024 * 1024):.1f} MB"
    store_status_label = store["status_label"][status][lang]
    store_label = f"{store_status_label} · {store['price_display']}"
    ms_status_label = ms_store["status_label"][ms_status][lang]
    ms_store_label = f"{ms_status_label} · {ms_store['price_display']}"
    repls = {
        "{{BI_NAME}}": html.escape(cfg["commercial_name"][lang]),
        "{{BI_SHORT_NAME}}": html.escape(cfg["short_name"]),
        "{{BI_TAGLINE}}": html.escape(cfg["tagline"][lang]),
        "{{BI_DESC}}": html.escape(cfg["description"][lang]),
        "{{BI_VERSION}}": html.escape(cfg["version"]),
        "{{BI_BUILD}}": html.escape(str(cfg.get("build", "1"))),
        "{{BI_PLATFORM}}": html.escape(cfg["platform"][lang]),
        "{{BI_ARCH}}": html.escape(cfg["architecture"][lang]),
        "{{BI_AVAILABILITY}}": html.escape(cfg["availability"]["label"][lang]),
        "{{BI_AVAILABILITY_NOTE}}": html.escape(cfg["availability"]["note"][lang]),
        "{{BI_PRICING_NOTE}}": html.escape(pricing.get("note", {}).get(lang, "")),
        "{{BI_PRICE}}": html.escape(store["price_display"]),
        "{{BI_PRICE_MODEL}}": html.escape(pricing.get("model", {}).get(lang, "")),
        "{{BI_STORE_NAME}}": html.escape(store["name"]),
        "{{BI_STORE_STATUS}}": html.escape(status),
        "{{BI_STORE_LABEL}}": html.escape(store_label),
        "{{BI_STORE_STATUS_LABEL}}": html.escape(store_status_label),
        "{{BI_STORE_CTA}}": store_cta_html(cfg, lang),
        "{{BI_STORE_NOTE}}": html.escape(store.get("note", {}).get(lang, "")),
        "{{BI_STORE_PRICE_NOTE}}": html.escape(
            store.get("price_note", {}).get(lang, "")
        ),
        "{{BI_STORE_URL}}": html.escape(app_store_url or ""),
        "{{BI_MS_STORE_NAME}}": html.escape(ms_store["name"]),
        "{{BI_MS_STORE_STATUS}}": html.escape(ms_status),
        "{{BI_MS_STORE_LABEL}}": html.escape(ms_store_label),
        "{{BI_MS_STORE_STATUS_LABEL}}": html.escape(ms_status_label),
        "{{BI_MS_STORE_CTA}}": store_cta_html(cfg, lang, "microsoft_store"),
        "{{BI_MS_STORE_NOTE}}": html.escape(ms_store.get("note", {}).get(lang, "")),
        "{{BI_MS_STORE_PRICE_NOTE}}": html.escape(
            ms_store.get("price_note", {}).get(lang, "")
        ),
        "{{BI_MS_STORE_URL}}": html.escape(ms_store_url or ""),
        "{{BI_MS_PLATFORM}}": html.escape(ms_store.get("platform", {}).get(lang, "")),
        "{{BI_MS_ARCH}}": html.escape(ms_store.get("architecture", {}).get(lang, "")),
        "{{BI_MS_PACKAGE}}": html.escape(ms_store.get("package", {}).get(lang, "")),
        "{{BI_PLATFORM_SUMMARY}}": html.escape(
            cfg.get("platform_summary", {}).get(lang, cfg["platform"][lang])
        ),
        "{{BI_ARCH_SUMMARY}}": html.escape(
            cfg.get("architecture_summary", {}).get(lang, cfg["architecture"][lang])
        ),
        "{{BI_DIRECT_LABEL}}": html.escape(direct.get("label", {}).get(lang, "")),
        "{{BI_DIRECT_NOTE}}": html.escape(direct.get("note", {}).get(lang, "")),
        "{{BI_DIRECT_STATUS}}": html.escape(direct.get("status", "")),
    }
    # Legacy direct-download artifact tokens are kept for historical/reference
    # fragments only; user-facing CTAs must use the store tokens above.
    if artifact:
        repls.update(
            {
                "{{BI_DMG_FILE}}": html.escape(artifact.get("dmg_filename", "")),
                "{{BI_DMG_SIZE}}": html.escape(dmg_mb),
                "{{BI_DMG_SHA256}}": html.escape(artifact.get("dmg_sha256", "")),
                "{{BI_SIGNING}}": html.escape(artifact.get("signing", "")),
                "{{BI_ENGINE_COMMIT}}": html.escape(artifact.get("engine_commit", "")),
                "{{BI_RAVEL_HEAD}}": html.escape(artifact.get("ravel_head", "")),
            }
        )
    for k, v in repls.items():
        text = text.replace(k, v)
    return text


def main() -> int:
    apps = json.loads((CONTENT_DIR / "apps.json").read_text(encoding="utf-8"))
    manifest = json.loads((CONTENT_DIR / "manifest.json").read_text(encoding="utf-8"))
    prod_cfg = json.loads(
        (CONTENT_DIR / "product.config.json").read_text(encoding="utf-8")
    )

    routes_pairs = []
    seen_pairs = set()

    for page in manifest:
        frag_path = PAGES_DIR / page["fragment"]
        body_html = apply_product_tokens(
            frag_path.read_text(encoding="utf-8"), prod_cfg, page["lang"]
        )
        if page.get("app_id"):
            rendered = render_strata_page(page, body_html, apps, prod_cfg)
        else:
            rendered = render_page(page, body_html, apps, prod_cfg)

        out_path = ROOT / page["route"] / "index.html"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(rendered, encoding="utf-8")

        pair = (page["en_route"], page["es_route"])
        if pair not in seen_pairs:
            seen_pairs.add(pair)
            routes_pairs.append(pair)

    sitemap_path = ROOT / "sitemap.xml"
    sitemap_path.write_text(build_sitemap(routes_pairs), encoding="utf-8")
    print(
        f"Built {len(manifest)} pages and updated sitemap.xml ({len(routes_pairs) * 2} URLs)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
