#!/usr/bin/env python3
"""
Syncs authorized public bilingual documentation from Documentation/{en,es}/
into web/starlight-docs/src/content/docs/{en,es}/, strictly EXCLUDING obid/
(draft / non-public). Also copies JSON catalogs into src/data/ and public
datasets into public/datasets/.

Safety rules:
- EN/ES source parity is verified before writing anything; a missing page in
  either language fails with a clear error.
- Existing destination pages that are not present in the Documentation source
  fail the sync instead of being silently deleted (e.g. tutorials 06-09 until
  their sources exist in Documentation/{en,es}/tutorials/).
- The destination is only replaced after the staged copy validates.
"""

from __future__ import annotations

import os
import pathlib
import re
import shutil
import sys
import tempfile

INRICATE_ROOT = pathlib.Path(
    os.environ.get("INRICATE_ROOT", "")
).expanduser() if os.environ.get("INRICATE_ROOT") else pathlib.Path(__file__).resolve().parents[2]
DOC_SRC = INRICATE_ROOT / "Documentation"
STARLIGHT_ROOT = INRICATE_ROOT / "web/starlight-docs"
DOCS_OUT = STARLIGHT_ROOT / "src/content/docs"
DATA_OUT = STARLIGHT_ROOT / "src/data"
DATASETS_SRC = DOC_SRC / "datasets"
DATASETS_OUT = STARLIGHT_ROOT / "public/datasets"
EXAMPLES_SRC = DOC_SRC / "examples"
EXAMPLES_OUT = STARLIGHT_ROOT / "public/examples"
CATALOGS_SRC = DOC_SRC / "catalogs"
CATALOGS_OUT = STARLIGHT_ROOT / "public/catalogs"

PUBLIC_SUBDIRS = ("prisma", "ravel", "etl", "developers", "tutorials")
PUBLIC_ROOT_FILES = ("index.md", "glossary.md")
# Destination path renames: user manual lives under /decode-bi/ in Starlight.
DIR_RENAMES = {"prisma": "decode-bi"}


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    sys.exit(1)


def fix_frontmatter_bools(text: str) -> str:
    text = re.sub(r"^(title:\s*)(TRUE|FALSE)\s*$", r'\1"\2"', text, flags=re.M)
    text = re.sub(r"^(\s*label:\s*)(TRUE|FALSE)\s*$", r'\1"\2"', text, flags=re.M)
    # Remove duplicate leading H1 right after YAML frontmatter since Starlight renders title as H1
    text = re.sub(
        r"^(---\n.*?\n---\n)\s*# [^\n]+\n+", r"\1\n", text, count=1, flags=re.S
    )
    return text


def strip_unpublished_links(text: str) -> str:
    """Keep link labels when the target is deliberately excluded from the site."""

    def repl(match):
        target = match.group(2)
        if target.startswith(("http://", "https://", "mailto:", "#")):
            return match.group(0)
        path = target.split("#", 1)[0].split("?", 1)[0]
        return match.group(1) if "obid" in path.split("/") else match.group(0)

    parts = re.split(r"(```.*?```)", text, flags=re.S)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl, parts[i])
    return "".join(parts)


def fix_relative_links(text: str, source_rel: str | None = None) -> str:
    # Starlight strips .md extensions and serves directory-based routes.
    # When source_rel is known (e.g. decode-bi/connectors.md), resolve each
    # relative Markdown link from the source file's directory and re-express it
    # from the rendered route directory (decode-bi/connectors/), adding the
    # extra ../ level that directory-style routing requires.
    rel_path = pathlib.PurePosixPath(source_rel) if source_rel else None
    if rel_path is not None:
        src_dir = rel_path.parent
        if rel_path.name == "index.md":
            out_dir = rel_path.parent
        else:
            out_dir = rel_path.with_suffix("")

    def repl(match):
        label = match.group(1)
        target = match.group(2).strip()
        if target.startswith(("http://", "https://", "mailto:", "#", "/")):
            return match.group(0)
        if "#" in target:
            path_part, fragment = target.split("#", 1)
            anchor = "#" + fragment
        else:
            path_part, anchor = target, ""
        if path_part.startswith("<") and path_part.endswith(">"):
            path_part = path_part[1:-1]
        if not path_part:
            return match.group(0)
        if rel_path is None:
            # Legacy standalone conversion (kept for callers outside sync).
            if path_part.endswith("/index.md"):
                path_part = path_part[:-8]
            elif path_part == "index.md":
                path_part = "./"
            elif path_part.endswith(".md"):
                path_part = path_part[:-3] + "/"
            return f"[{label}]({path_part}{anchor})"
        if not path_part.endswith(".md"):
            return match.group(0)
        resolved = pathlib.PurePosixPath(
            pathlib.PurePosixPath(src_dir, path_part).as_posix()
        )
        # Normalize .. segments (PurePosixPath does not collapse them).
        normalized = []
        for segment in resolved.parts:
            if segment in ("", "."):
                continue
            if segment == "..":
                if normalized:
                    normalized.pop()
                continue
            normalized.append(segment)
        resolved = pathlib.PurePosixPath(*normalized)
        if resolved.parts and resolved.parts[0] in DIR_RENAMES:
            resolved = pathlib.PurePosixPath(
                DIR_RENAMES[resolved.parts[0]], *resolved.parts[1:]
            )
        parts = list(resolved.parts)
        if not parts:
            target_dir = pathlib.PurePosixPath(".")
        elif parts[-1] == "index.md":
            target_dir = (
                pathlib.PurePosixPath(*parts[:-1])
                if len(parts) > 1
                else pathlib.PurePosixPath(".")
            )
        else:
            parts[-1] = parts[-1][:-3]
            target_dir = pathlib.PurePosixPath(*parts)
        rel = pathlib.PurePosixPath(
            __import__("os")
            .path.relpath(str(target_dir), str(out_dir))
            .replace("\\", "/")
        )
        rel_str = rel.as_posix()
        if rel_str == ".":
            rel_str = "./"
        elif not rel_str.endswith("/"):
            rel_str += "/"
        return f"[{label}]({rel_str}{anchor})"

    # Only rewrite links outside fenced code blocks
    parts = re.split(r"(```.*?```)", text, flags=re.S)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl, parts[i])
    return strip_unpublished_links("".join(parts))


def dataset_link_repl(match):
    label = match.group(1).strip()
    path = match.group(2)
    filename = path.rsplit("/", 1)[-1]
    return f"[{label}](/docs/bi/datasets/{filename})"


def public_asset_link_repl(match):
    label = match.group(1).strip().strip("`")
    path = match.group(2)
    parts = path.split("/")
    kind = next((p for p in parts if p in ("examples", "catalogs")), None)
    if kind is None:
        return match.group(0)
    rel = "/".join(parts[parts.index(kind) + 1 :])
    if label.startswith(("../", "./")) or "/" in label or "." in label.split()[0]:
        label = f"`{kind}/{rel}`"
    return f"[{label}](/docs/bi/{kind}/{rel})"


def collect_source_files(lang: str) -> dict[str, pathlib.Path]:
    """Return relative path -> source file for one language."""
    lang_src = DOC_SRC / lang
    if not lang_src.is_dir():
        fail(f"Documentation source directory not found: {lang_src}")
    files: dict[str, pathlib.Path] = {}
    for fname in PUBLIC_ROOT_FILES:
        src_f = lang_src / fname
        if not src_f.is_file():
            fail(f"Required documentation root file missing: {src_f}")
        files[pathlib.PurePosixPath(fname)] = src_f
    for sub in PUBLIC_SUBDIRS:
        sub_src = lang_src / sub
        if not sub_src.exists():
            continue
        for md in sorted(sub_src.rglob("*.md")):
            rel = pathlib.PurePosixPath(md.relative_to(lang_src).as_posix())
            if rel.parts and rel.parts[0] in DIR_RENAMES:
                rel = pathlib.PurePosixPath(DIR_RENAMES[rel.parts[0]], *rel.parts[1:])
            files[rel] = md
    return files


def collect_existing_docs() -> dict[str, set[str]]:
    existing: dict[str, set[str]] = {"en": set(), "es": set()}
    if not DOCS_OUT.exists():
        return existing
    for lang in ("en", "es"):
        lang_dir = DOCS_OUT / lang
        if lang_dir.is_dir():
            existing[lang] = {
                p.relative_to(lang_dir).as_posix() for p in lang_dir.rglob("*.md")
            }
    return existing


def main() -> int:
    sources = {lang: collect_source_files(lang) for lang in ("en", "es")}

    # 1. EN/ES source parity
    en_set = {str(p) for p in sources["en"].keys()}
    es_set = {str(p) for p in sources["es"].keys()}
    only_en = sorted(en_set - es_set)
    only_es = sorted(es_set - en_set)
    if only_en or only_es:
        lines = ["Documentation EN/ES parity check failed:"]
        if only_en:
            lines.append("  Missing in Documentation/es: " + ", ".join(only_en))
        if only_es:
            lines.append("  Missing in Documentation/en: " + ", ".join(only_es))
        fail("\n".join(lines))

    # 2. Refuse to delete destination pages that have no source (e.g. tutorials 06-09)
    existing = collect_existing_docs()
    missing_by_lang: dict[str, list[str]] = {}
    for lang in ("en", "es"):
        source_set = {str(p) for p in sources[lang].keys()}
        missing = sorted(existing[lang] - source_set)
        if missing:
            missing_by_lang[lang] = missing
    if missing_by_lang:
        lines = [
            "Refusing to delete destination documentation pages that are not present in Documentation sources.",
            "Move or copy their sources into Documentation/{en,es}/ first (for example tutorials 06-09):",
        ]
        for lang, missing in missing_by_lang.items():
            lines.append(f"  [{lang}] " + ", ".join(missing))
        fail("\n".join(lines))

    # 3. Stage the full docs tree and validate before swapping
    STARLIGHT_ROOT.mkdir(parents=True, exist_ok=True)
    staging_root = pathlib.Path(
        tempfile.mkdtemp(prefix=".sync-docs-", dir=STARLIGHT_ROOT)
    )
    try:
        staged_docs = staging_root / "docs"
        copied = 0
        for lang in ("en", "es"):
            lang_out = staged_docs / lang
            lang_out.mkdir(parents=True, exist_ok=True)
            for rel, src_file in sources[lang].items():
                dest = lang_out / pathlib.Path(*rel.parts)
                dest.parent.mkdir(parents=True, exist_ok=True)
                content = src_file.read_text("utf-8")
                if str(rel) in PUBLIC_ROOT_FILES:
                    content = fix_relative_links(content, source_rel=str(rel))
                    # Remove lines referencing the excluded obid draft from root index
                    content = re.sub(r"^.*obid/.*$\n?", "", content, flags=re.M)
                    content = content.replace("(./prisma/", "(./decode-bi/")
                else:
                    content = fix_frontmatter_bools(
                        fix_relative_links(content, source_rel=str(rel))
                    )
                    content = re.sub(
                        r"\[([^\]]+)\]\((?:\.\./)+datasets/([^)]+)\)",
                        dataset_link_repl,
                        content,
                    )
                    content = re.sub(
                        r"\[([^\]]+)\]\(((?:\.\./)+(?:examples|catalogs)/[^)]+)\)",
                        public_asset_link_repl,
                        content,
                    )
                dest.write_text(content, encoding="utf-8")
                copied += 1

        # Atomic-ish swap: keep old tree until staging is in place.
        backup = staging_root / "previous"
        if DOCS_OUT.exists():
            DOCS_OUT.rename(backup)
        staged_docs.rename(DOCS_OUT)
    except Exception:
        if (staging_root / "previous").exists() and not DOCS_OUT.exists():
            (staging_root / "previous").rename(DOCS_OUT)
        shutil.rmtree(staging_root, ignore_errors=True)
        raise

    # 4. Catalogs
    DATA_OUT.mkdir(parents=True, exist_ok=True)
    catalog_count = 0
    for cat in sorted((DOC_SRC / "catalogs").glob("*.json")):
        shutil.copy2(cat, DATA_OUT / cat.name)
        catalog_count += 1

    # 5. Public datasets (CSV) -> public/datasets/
    dataset_count = 0
    if DATASETS_SRC.is_dir():
        staging_datasets = staging_root / "datasets"
        staging_datasets.mkdir(parents=True, exist_ok=True)
        for csv in sorted(DATASETS_SRC.glob("*.csv")):
            shutil.copy2(csv, staging_datasets / csv.name)
            dataset_count += 1
        dataset_files = sorted(p.name for p in staging_datasets.glob("*.csv"))
        dataset_links = "\n".join(
            f'      <li><a href="{name}">{name}</a></li>' for name in dataset_files
        )
        (staging_datasets / "index.html").write_text(
            "<!doctype html>\n"
            '<html lang="en">\n'
            "  <head>\n"
            '    <meta charset="utf-8">\n'
            '    <meta name="viewport" content="width=device-width, initial-scale=1">\n'
            "    <title>Decode BI practice datasets</title>\n"
            "    <style>\n"
            "      body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; max-width: 46rem; margin: 3rem auto; padding: 0 1.25rem; line-height: 1.6; color: #16181c; }\n"
            "      h1 { font-size: 1.75rem; line-height: 1.2; }\n"
            "      a { color: #0f4c81; }\n"
            "      li { margin: .35rem 0; }\n"
            "    </style>\n"
            "  </head>\n"
            "  <body>\n"
            "    <h1>Decode BI practice datasets</h1>\n"
            "    <p>Synthetic CSV files used by the guided tutorials. No personal or customer data.</p>\n"
            "    <p>Datos CSV sintéticos usados por los tutoriales guiados. Sin datos personales ni de clientes.</p>\n"
            "    <ul>\n"
            f"{dataset_links}\n"
            "    </ul>\n"
            '    <p><a href="/docs/bi/en/tutorials/">Guided tutorials (English)</a> · <a href="/docs/bi/es/tutorials/">Tutoriales guiados (Español)</a></p>\n'
            "  </body>\n"
            "</html>\n",
            encoding="utf-8",
        )
        DATASETS_OUT.parent.mkdir(parents=True, exist_ok=True)
        if DATASETS_OUT.exists():
            shutil.rmtree(DATASETS_OUT)
        staging_datasets.rename(DATASETS_OUT)

    # 6. Public examples and catalogs referenced by developer docs.
    copied_assets = 0
    for src_dir, dest_dir in (
        (EXAMPLES_SRC, EXAMPLES_OUT),
        (CATALOGS_SRC, CATALOGS_OUT),
    ):
        if not src_dir.is_dir():
            continue
        if dest_dir.exists():
            shutil.rmtree(dest_dir)
        shutil.copytree(src_dir, dest_dir)
        copied_assets += sum(1 for p in dest_dir.rglob("*") if p.is_file())
    dataset_count += copied_assets

    shutil.rmtree(staging_root, ignore_errors=True)
    print(
        f"Synced {copied} public bilingual Markdown pages into Starlight (OBID excluded), "
        f"{catalog_count} catalogs, and {dataset_count} datasets."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
