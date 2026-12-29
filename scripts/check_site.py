#!/usr/bin/env python3
"""
Local static-site checker for the Inricate website (no external dependencies).

Validates:
- content/manifest.json route pairs (EN <-> ES), fragments, and generated pages
- generated HTML: local href/src targets resolve to files, images have
  alt/width/height, tables are accessible on user-facing pages, no unresolved
  template tokens
- canonical / hreflang / og:url / og:image metadata and sitemap.xml coherence
- JSON-LD validity and store state consistency (no offers/price while pending)
- forbidden/obsolete terms on user-facing pages
"""

from __future__ import annotations

import json
import re
import sys
import urllib.parse
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
BASE_URL = "https://inricate.xyz"

VOID_TAGS = {
    "area",
    "base",
    "br",
    "col",
    "embed",
    "hr",
    "img",
    "input",
    "link",
    "meta",
    "param",
    "source",
    "track",
    "wbr",
}

EXTERNAL_PREFIXES = (
    "http://",
    "https://",
    "//",
    "mailto:",
    "tel:",
    "data:",
    "javascript:",
)


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[tuple[str, dict[str, str]]] = []
        self.links: list[tuple[str, str, str]] = []
        self.external_requests: list[tuple[str, str, str]] = []
        self.images: list[dict[str, str | None]] = []
        self.tables: list[dict] = []
        self.current_table: dict | None = None
        self.json_ld: list[str] = []
        self._in_json_ld = False
        self._json_ld_buf: list[str] = []
        self._in_title = False
        self._title_buf: list[str] = []
        self._in_caption = False
        self._caption_buf: list[str] = []
        self.title = ""
        self.html_lang = ""
        self.canonical: str | None = None
        self.alternates: dict[str, str] = {}
        self.meta: dict[str, str] = {}

    def _inside_class(self, needle: str) -> bool:
        for _, attrs in self.stack:
            if needle in (attrs.get("class") or "").split():
                return True
        return False

    def handle_starttag(
        self, tag: str, attrs_list: list[tuple[str, str | None]]
    ) -> None:
        attrs = {k: (v if v is not None else "") for k, v in attrs_list}
        if tag == "html":
            self.html_lang = attrs.get("lang", "")
        if tag == "title":
            self._in_title = True
        if tag == "a" and attrs.get("href"):
            self.links.append(("a", "href", attrs["href"]))
        if tag == "link" and attrs.get("href"):
            rel = (attrs.get("rel") or "").lower().split()
            if "canonical" in rel:
                self.canonical = attrs["href"]
            if "alternate" in rel and attrs.get("hreflang"):
                self.alternates[attrs["hreflang"]] = attrs["href"]
            if (
                "stylesheet" in rel
                or "icon" in rel
                or "preload" in rel
                or "preconnect" in rel
                or "dns-prefetch" in rel
            ):
                self.external_requests.append((tag, "href", attrs["href"]))
            self.links.append(("link", "href", attrs["href"]))
        if tag == "script":
            if attrs.get("src"):
                self.links.append(("script", "src", attrs["src"]))
                self.external_requests.append((tag, "src", attrs["src"]))
            if (attrs.get("type") or "").lower() == "application/ld+json":
                self._in_json_ld = True
                self._json_ld_buf = []
        if tag == "img":
            self.images.append(attrs)
            if attrs.get("src"):
                self.links.append(("img", "src", attrs["src"]))
                self.external_requests.append((tag, "src", attrs["src"]))
        if tag == "source" and attrs.get("srcset"):
            for part in attrs["srcset"].split(","):
                candidate = part.strip().split(" ")[0]
                if candidate:
                    self.links.append(("source", "srcset", candidate))
                    self.external_requests.append((tag, "srcset", candidate))
        if tag == "meta":
            key = attrs.get("property") or attrs.get("name")
            if key and "content" in attrs:
                self.meta[key] = attrs["content"]
        if tag == "table":
            self.current_table = {
                "attrs": attrs,
                "caption": "",
                "wrapped": self._inside_class("spec-table-wrap"),
                "th_without_scope": 0,
                "th_count": 0,
            }
            self._caption_buf = []
        if tag == "caption" and self.current_table is not None:
            self._in_caption = True
            self._caption_buf = []
        if tag == "th" and self.current_table is not None:
            self.current_table["th_count"] += 1
            scope = (attrs.get("scope") or "").strip()
            if scope not in ("col", "row"):
                self.current_table["th_without_scope"] += 1
        if tag not in VOID_TAGS:
            self.stack.append((tag, attrs))

    def handle_startendtag(
        self, tag: str, attrs_list: list[tuple[str, str | None]]
    ) -> None:
        # Process as start+end for void/self-closing tags without pushing.
        self.handle_starttag(tag, attrs_list)
        if tag not in VOID_TAGS and self.stack and self.stack[-1][0] == tag:
            self.handle_endtag(tag)

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False
            self.title = "".join(self._title_buf).strip()
        if tag == "caption" and self.current_table is not None:
            self._in_caption = False
            self.current_table["caption"] = "".join(self._caption_buf).strip()
        if tag == "table" and self.current_table is not None:
            self.tables.append(self.current_table)
            self.current_table = None
        if tag == "script" and self._in_json_ld:
            self._in_json_ld = False
            self.json_ld.append("".join(self._json_ld_buf))
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self._title_buf.append(data)
        if self._in_caption:
            self._caption_buf.append(data)
        if self._in_json_ld:
            self._json_ld_buf.append(data)


def is_local(url: str) -> bool:
    u = url.strip()
    if not u:
        return False
    if u.startswith("#"):
        return False
    return not u.lower().startswith(EXTERNAL_PREFIXES)


def resolve_local(page_file: Path, url: str) -> Path:
    clean = url.split("#", 1)[0].split("?", 1)[0]
    clean = urllib.parse.unquote(clean)
    if clean.startswith("/"):
        target = ROOT / clean.lstrip("/")
    else:
        target = page_file.parent / clean
    target = target.resolve(strict=False)
    if target.is_dir():
        return target / "index.html"
    return target


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    checks = 0

    manifest_path = CONTENT / "manifest.json"
    prod_cfg = json.loads((CONTENT / "product.config.json").read_text(encoding="utf-8"))
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    store_status = prod_cfg.get("store", {}).get("status", "pending")
    store_url = prod_cfg.get("store", {}).get("app_store_url")
    ms_store = prod_cfg.get("microsoft_store")
    ms_status = ms_store.get("status", "pending") if isinstance(ms_store, dict) else None
    ms_url = ms_store.get("url") if isinstance(ms_store, dict) else None

    # --- Store configuration consistency --------------------------------
    if not isinstance(ms_store, dict):
        errors.append("product.config.json: missing microsoft_store block")
    else:
        checks += 1
        if ms_status not in ("pending", "live"):
            errors.append(
                f"product.config.json: invalid microsoft_store.status {ms_status!r}"
            )
        if ms_status == "pending" and ms_url:
            errors.append(
                "product.config.json: microsoft_store.url must be null while microsoft_store.status is pending"
            )
        if ms_status == "live" and not ms_url:
            errors.append(
                "product.config.json: microsoft_store.url is required when microsoft_store.status is live"
            )
        if ms_store.get("price") != prod_cfg.get("store", {}).get("price"):
            errors.append(
                "product.config.json: microsoft_store.price must match Mac App Store price"
            )
        if (
            ms_store.get("pricing_model") != "paid_upfront"
            or not ms_store.get("one_time_purchase")
            or ms_store.get("subscription")
            or ms_store.get("iap")
            or ms_store.get("trial")
            or ms_store.get("restore_purchases")
        ):
            errors.append(
                "product.config.json: microsoft_store must be a one-time paid app with no subscription, IAP, trial or restore"
            )
        if prod_cfg.get("pricing", {}).get("commercial_price") != 19.99:
            errors.append(
                "product.config.json: commercial_price must remain USD 19.99"
            )

    # --- Manifest & route pair validation -------------------------------
    pairs: dict[str, dict[str, dict]] = {}
    seen_routes: set[str] = set()
    for page in manifest:
        checks += 1
        for key in (
            "lang",
            "route",
            "en_route",
            "es_route",
            "alt_route",
            "fragment",
            "title",
            "description",
        ):
            if key not in page:
                errors.append(f"manifest: entry missing '{key}': {page}")
        lang = page.get("lang")
        if lang not in ("en", "es"):
            errors.append(
                f"manifest: invalid lang {lang!r} on route {page.get('route')!r}"
            )
        route = page.get("route", "")
        if route in seen_routes:
            errors.append(f"manifest: duplicate route {route!r}")
        seen_routes.add(route)
        frag = CONTENT / "pages" / page.get("fragment", "")
        if not frag.is_file():
            errors.append(
                f"manifest: fragment missing for route {route!r}: {frag.relative_to(ROOT)}"
            )
        if lang == "en" and route != page.get("en_route"):
            errors.append(f"manifest: EN route mismatch on {route!r}")
        if lang == "es" and route != page.get("es_route"):
            errors.append(f"manifest: ES route mismatch on {route!r}")
        if page.get("alt_route") != (
            page.get("es_route") if lang == "en" else page.get("en_route")
        ):
            errors.append(f"manifest: alt_route mismatch on {route!r}")
        pair = pairs.setdefault(page.get("en_route", ""), {})
        if lang in pair:
            errors.append(
                f"manifest: duplicate {lang} entry for pair {page.get('en_route')!r}"
            )
        pair[lang] = page

    for en_route, pair in pairs.items():
        if "en" not in pair or "es" not in pair:
            errors.append(f"manifest: EN/ES pair incomplete for en_route={en_route!r}")
        elif pair["es"].get("es_route") != pair["en"].get("es_route"):
            errors.append(f"manifest: es_route differs between EN/ES for {en_route!r}")

    # --- Generated pages ------------------------------------------------
    generated_pages = 0
    html_files: dict[str, tuple[Path, PageParser, dict]] = {}
    for page in manifest:
        route = page["route"]
        out_file = (ROOT / route / "index.html").resolve(strict=False)
        if not out_file.is_file():
            errors.append(
                f"generated page missing for route {route!r}: {out_file.relative_to(ROOT)}"
            )
            continue
        generated_pages += 1
        parser = PageParser()
        text = out_file.read_text(encoding="utf-8")
        parser.feed(text)
        html_files[route] = (out_file, parser, page)

        # unresolved tokens
        for token in re.findall(r"\{\{[A-Z0-9_]+\}\}", text):
            errors.append(
                f"{out_file.relative_to(ROOT)}: unresolved template token {token}"
            )

        # metadata / canonical / hreflang
        checks += 1
        expected_canonical = f"{BASE_URL}/{route}"
        if parser.canonical != expected_canonical:
            errors.append(
                f"{route}: canonical {parser.canonical!r} != {expected_canonical!r}"
            )
        expected_en = f"{BASE_URL}/{page['en_route']}"
        expected_es = f"{BASE_URL}/{page['es_route']}"
        for hreflang, expected in (
            ("en", expected_en),
            ("es", expected_es),
            ("x-default", expected_en),
        ):
            if parser.alternates.get(hreflang) != expected:
                errors.append(
                    f"{route}: hreflang {hreflang} is {parser.alternates.get(hreflang)!r}, expected {expected!r}"
                )
        if parser.html_lang != page["lang"]:
            errors.append(
                f"{route}: html lang {parser.html_lang!r} != {page['lang']!r}"
            )
        if parser.meta.get("og:url") != expected_canonical:
            errors.append(f"{route}: og:url {parser.meta.get('og:url')!r} != canonical")
        if not parser.title:
            errors.append(f"{route}: empty <title>")
        if not parser.meta.get("description"):
            errors.append(f"{route}: missing meta description")

        # No third-party requests (fonts, scripts, styles, images)
        for tag, attr, url in parser.external_requests:
            if url.lower().startswith(("http://", "https://", "//")):
                errors.append(
                    f"{route}: external third-party request {tag}[{attr}]={url!r}"
                )
        for bad in ("fonts.googleapis.com", "fonts.gstatic.com"):
            if bad in text:
                errors.append(f"{route}: forbidden external font reference {bad!r}")

        # og/twitter image local file resolution
        for key in ("og:image", "twitter:image"):
            val = parser.meta.get(key)
            if not val:
                continue
            if val.startswith(BASE_URL + "/"):
                rel = val[len(BASE_URL) + 1 :]
                img_file = (ROOT / rel.split("#", 1)[0].split("?", 1)[0]).resolve(
                    strict=False
                )
                if not img_file.is_file():
                    errors.append(f"{route}: {key} image missing: {rel}")
            else:
                errors.append(
                    f"{route}: {key} should be an absolute {BASE_URL} URL: {val}"
                )

        # JSON-LD
        for raw in parser.json_ld:
            try:
                data = json.loads(raw)
            except json.JSONDecodeError as exc:
                errors.append(f"{route}: invalid JSON-LD ({exc})")
                continue
            nodes = data.get("@graph", [data]) if isinstance(data, dict) else []
            for node in nodes:
                if not isinstance(node, dict):
                    continue
                if node.get("@type") == "SoftwareApplication" and node.get(
                    "name"
                ) == prod_cfg.get("commercial_name", {}).get("en"):
                    live_urls = []
                    if store_status == "live" and store_url:
                        live_urls.append(store_url)
                    if ms_status == "live" and ms_url:
                        live_urls.append(ms_url)
                    offers = node.get("offers")
                    if offers is not None:
                        offer_list = offers if isinstance(offers, list) else [offers]
                        if not live_urls:
                            errors.append(
                                f"{route}: JSON-LD offers present while all stores are pending"
                            )
                        for offer in offer_list:
                            if not isinstance(offer, dict) or offer.get("url") not in live_urls:
                                errors.append(
                                    f"{route}: JSON-LD offer does not match a live store URL"
                                )
                    elif live_urls:
                        errors.append(
                            f"{route}: JSON-LD offers missing while a store is live"
                        )

        # Images: alt, width, height
        for img in parser.images:
            src = (img.get("src") or "").strip()
            if src == "" and img.get("id") == "inricate-lightbox-img":
                pass
            if "alt" not in img:
                errors.append(f"{route}: <img> without alt (src={src!r})")
            for dim in ("width", "height"):
                val = img.get(dim)
                if val is None or not str(val).isdigit() or int(val) <= 0:
                    errors.append(
                        f"{route}: <img> missing/invalid {dim} (src={src!r}, {dim}={val!r})"
                    )

        # Local links/src resolve
        for tag, attr, url in parser.links:
            if not is_local(url):
                continue
            target = resolve_local(out_file, url)
            checks += 1
            if not target.is_file():
                try:
                    shown = target.relative_to(ROOT)
                except ValueError:
                    shown = target
                errors.append(f"{route}: broken local {tag}[{attr}]={url!r} -> {shown}")

        # Tables accessibility on selected user-facing pages
        managed_table_routes = (
            route == ""
            or route == "es/"
            or route.startswith("products/decode-bi/")
            or route.startswith("es/products/decode-bi/")
            or route
            in {
                "docs/",
                "es/docs/",
                "support/",
                "es/support/",
                "company/",
                "es/company/",
                "legal/",
                "es/legal/",
            }
        )
        if managed_table_routes:
            for table in parser.tables:
                checks += 1
                if not table["caption"]:
                    errors.append(f"{route}: <table> missing <caption>")
                if not table["wrapped"]:
                    errors.append(f"{route}: <table> is not inside .spec-table-wrap")
                if table["th_without_scope"]:
                    errors.append(
                        f'{route}: <table> has {table["th_without_scope"]} <th> without scope="col"|"row"'
                    )

        # Forbidden / obsolete terms
        user_route = (
            route == ""
            or route == "es/"
            or route.startswith("products/decode-bi/")
            or route.startswith("es/products/decode-bi/")
            or route
            in {
                "docs/",
                "es/docs/",
                "support/",
                "es/support/",
                "company/",
                "es/company/",
                "legal/",
                "es/legal/",
            }
        )
        body_text = text
        if user_route:
            for term in (
                "Buy Decode BI 1.0 on Gumroad",
                "Comprar Decode BI 1.0 en Gumroad",
                "inricate.gumroad.com",
                "updates.inricate.xyz",
                "PENDING_RC",
                "NOTARIZED",
                "Windows and Linux desktop builds are not offered",
                "No se ofrecen compilaciones de escritorio para Windows ni Linux",
                "Solo macOS",
            ):
                if term in body_text:
                    errors.append(f"{route}: forbidden obsolete term {term!r}")
            for term in ("inricate.pages.dev", "GitHub Pages"):
                if term in body_text:
                    errors.append(f"{route}: obsolete hosting reference {term!r}")
            for term in ("LicenseProgramKind", "mas-storekit", "prisma-cli"):
                if term in body_text:
                    errors.append(
                        f"{route}: internal/developer term {term!r} on user page"
                    )
            if "Gumroad" in body_text and not (
                route.startswith("products/decode-bi/download/")
                or route.startswith("es/products/decode-bi/download/")
                or route.startswith("products/decode-bi/licensing/")
                or route.startswith("es/products/decode-bi/licensing/")
                or route.startswith("products/decode-bi/changelog/")
                or route.startswith("es/products/decode-bi/changelog/")
            ):
                errors.append(f"{route}: unexpected Gumroad mention on user page")

        # CTA sanity: pending stores must not link to a store/checkout or
        # claim availability before approval.
        if route.startswith("products/decode-bi/") or route.startswith(
            "es/products/decode-bi/"
        ):
            if store_status == "pending" and "apps.apple.com" in body_text:
                errors.append(
                    f"{route}: Apple App Store link present while store.status is pending"
                )
            if ms_status == "pending":
                for store_host in (
                    "apps.microsoft.com",
                    "microsoft.com/store",
                    "www.microsoft.com/store",
                    "aka.ms/microsoftstore",
                ):
                    if store_host in body_text.lower():
                        errors.append(
                            f"{route}: Microsoft Store link ({store_host}) present while microsoft_store.status is pending"
                        )
                for claim in (
                    "Available on Microsoft Store",
                    "Available on the Microsoft Store",
                    "Disponible en Microsoft Store",
                    "Disponible en la Microsoft Store",
                    "Download from Microsoft Store",
                    "Download on Microsoft Store",
                    "Descargar en Microsoft Store",
                ):
                    if claim in body_text:
                        errors.append(
                            f"{route}: Microsoft Store availability claim {claim!r} while status is pending"
                        )

    # --- Sitemap check --------------------------------------------------
    sitemap_path = ROOT / "sitemap.xml"
    if not sitemap_path.is_file():
        errors.append("sitemap.xml missing")
    else:
        try:
            tree = ET.parse(sitemap_path)
            ns = {
                "s": "http://www.sitemaps.org/schemas/sitemap/0.9",
                "x": "http://www.w3.org/1999/xhtml",
            }
            root = tree.getroot()
            locs: dict[str, dict[str, str]] = {}
            for url_el in root.findall("s:url", ns):
                loc = (
                    url_el.findtext("s:loc", default="", namespaces=ns) or ""
                ).strip()
                if loc in locs:
                    errors.append(f"sitemap.xml: duplicate loc {loc}")
                alts = {}
                for link in url_el.findall("x:link", ns):
                    alts[link.attrib.get("hreflang", "")] = link.attrib.get("href", "")
                locs[loc] = alts
            expected_locs = set()
            for page in manifest:
                for loc_route in (page["en_route"], page["es_route"]):
                    expected_locs.add(f"{BASE_URL}/{loc_route}")
            for loc in sorted(expected_locs):
                if loc not in locs:
                    errors.append(f"sitemap.xml: missing URL {loc}")
                    continue
                pair = pairs.get(
                    next(
                        (
                            p["en_route"]
                            for p in manifest
                            if f"{BASE_URL}/{p['route']}" == loc
                        ),
                        "",
                    ),
                    {},
                )
                if pair:
                    en_url = f"{BASE_URL}/{pair['en']['en_route']}"
                    es_url = f"{BASE_URL}/{pair['es']['es_route']}"
                    alts = locs[loc]
                    if (
                        alts.get("en") != en_url
                        or alts.get("es") != es_url
                        or alts.get("x-default") != en_url
                    ):
                        errors.append(
                            f"sitemap.xml: hreflang alternates mismatch for {loc}"
                        )
            extra = sorted(set(locs) - expected_locs)
            if extra:
                errors.append(f"sitemap.xml: unexpected URLs: {extra[:5]}")
            checks += 1
        except ET.ParseError as exc:
            errors.append(f"sitemap.xml: XML parse error: {exc}")

    # --- Built Starlight documentation checks --------------------------
    docs_root = ROOT / "docs/bi"
    if docs_root.is_dir():
        doc_pages = sorted(docs_root.rglob("*.html"))
        en_docs = [
            p for p in doc_pages if p.relative_to(docs_root).parts[:1] == ("en",)
        ]
        es_docs = [
            p for p in doc_pages if p.relative_to(docs_root).parts[:1] == ("es",)
        ]
        checks += 1
        if len(en_docs) != len(es_docs):
            errors.append(
                f"docs: EN/ES page count mismatch ({len(en_docs)} EN vs {len(es_docs)} ES)"
            )
        required_docs = [
            docs_root / "en/tutorials/01-first-project-financial/index.html",
            docs_root / "en/tutorials/06-operational-reporting-dashboard/index.html",
            docs_root / "en/tutorials/09-sales-funnel-territory/index.html",
            docs_root / "en/decode-bi/getting-started/index.html",
            docs_root / "en/decode-bi/platforms/index.html",
            docs_root / "es/tutorials/01-first-project-financial/index.html",
            docs_root / "es/decode-bi/getting-started/index.html",
            docs_root / "es/decode-bi/platforms/index.html",
            docs_root / "datasets/financial_sample.csv",
            docs_root / "images/docs/model-en.webp",
            docs_root / "images/docs/model-es.webp",
        ]
        for req in required_docs:
            checks += 1
            if not req.is_file():
                errors.append(
                    f"docs: required built file missing: {req.relative_to(ROOT)}"
                )
        checks += 1
        if (docs_root / "en/decode-flow").exists() or (
            docs_root / "es/decode-flow"
        ).exists():
            errors.append("docs: stale decode-flow route still built")
        docs_broken = 0
        for page in doc_pages:
            route = page.relative_to(ROOT).as_posix()
            try:
                text = page.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            checks += 1
            if "fonts.googleapis" in text or "fonts.gstatic" in text:
                errors.append(f"{route}: external Google Fonts request in built docs")
            seen_urls: set[str] = set()
            for match in re.finditer(r'\b(?:href|src)=["\']([^"\']+)["\']', text):
                url = match.group(1).strip()
                if not url or url in seen_urls or not is_local(url):
                    continue
                seen_urls.add(url)
                clean = urllib.parse.unquote(url.split("#", 1)[0].split("?", 1)[0])
                if not clean:
                    continue
                if clean.startswith("/docs/bi/"):
                    target = docs_root / clean[len("/docs/bi/") :]
                elif clean.startswith("/"):
                    target = ROOT / clean.lstrip("/")
                else:
                    target = page.parent / clean
                checks += 1
                if not (target.is_file() or (target / "index.html").is_file()):
                    docs_broken += 1
                    if docs_broken <= 15:
                        errors.append(f"{route}: broken docs link {url!r}")

    # --- Summary --------------------------------------------------------
    print("Inricate site check")
    print(f"  manifest entries: {len(manifest)} ({len(pairs)} EN/ES pairs)")
    print(f"  generated pages:  {generated_pages}")
    print(f"  checks run:       {checks}")
    if warnings:
        print(f"Warnings ({len(warnings)}):")
        for w in warnings:
            print(f"  - {w}")
    if errors:
        print(f"FAILED with {len(errors)} error(s):")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("OK: all checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
