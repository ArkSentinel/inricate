#!/usr/bin/env python3
"""
Syncs authorized public bilingual documentation from Documentation/{en,es}/
into web/starlight-docs/src/content/docs/{en,es}/, strictly EXCLUDING obid/
(draft / non-public). Also copies JSON catalogs into src/data/.
"""
import pathlib
import re
import shutil

INRICATE_ROOT = pathlib.Path("/Volumes/Disco 2/prototipos/inricate")
DOC_SRC = INRICATE_ROOT / "Documentation"
STARLIGHT_ROOT = INRICATE_ROOT / "web/starlight-docs"
DOCS_OUT = STARLIGHT_ROOT / "src/content/docs"
DATA_OUT = STARLIGHT_ROOT / "src/data"

PUBLIC_SUBDIRS = ("prisma", "ravel", "etl", "developers", "tutorials")
PUBLIC_ROOT_FILES = ("index.md", "glossary.md")


def fix_frontmatter_bools(text: str) -> str:
    text = re.sub(r"^(title:\s*)(TRUE|FALSE)\s*$", r'\1"\2"', text, flags=re.M)
    text = re.sub(r"^(\s*label:\s*)(TRUE|FALSE)\s*$", r'\1"\2"', text, flags=re.M)
    # Remove duplicate leading H1 right after YAML frontmatter since Starlight renders title as H1
    text = re.sub(r"^(---\n.*?\n---\n)\s*# [^\n]+\n+", r"\1\n", text, count=1, flags=re.S)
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


def fix_relative_links(text: str) -> str:
    # Starlight strips .md extensions and serves directory-based routes;
    # keep relative links valid by converting foo.md -> foo/ or ../foo.md -> ../foo/
    # while leaving index.md -> ./ or ../
    def repl(match):
        label = match.group(1)
        target = match.group(2)
        if target.startswith(("http://", "https://", "mailto:", "#")):
            return match.group(0)
        if "#" in target:
            path_part, anchor = target.split("#", 1)
            anchor = "#" + anchor
        else:
            path_part, anchor = target, ""
        if path_part.endswith("/index.md"):
            path_part = path_part[:-8]
        elif path_part == "index.md":
            path_part = "./"
        elif path_part.endswith(".md"):
            path_part = path_part[:-3] + "/"
        return f"[{label}]({path_part}{anchor})"

    # Only rewrite links outside fenced code blocks
    parts = re.split(r"(```.*?```)", text, flags=re.S)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl, parts[i])
    return strip_unpublished_links("".join(parts))


def main():
    if DOCS_OUT.exists():
        shutil.rmtree(DOCS_OUT)
    DOCS_OUT.mkdir(parents=True, exist_ok=True)
    DATA_OUT.mkdir(parents=True, exist_ok=True)

    # Copy JSON catalogs (excluding any unreleased internal-only fields if needed)
    for cat in (DOC_SRC / "catalogs").glob("*.json"):
        shutil.copy2(cat, DATA_OUT / cat.name)

    copied = 0
    for lang in ("en", "es"):
        lang_src = DOC_SRC / lang
        lang_out = DOCS_OUT / lang
        lang_out.mkdir(parents=True, exist_ok=True)

        for fname in PUBLIC_ROOT_FILES:
            src_f = lang_src / fname
            if src_f.exists():
                content = fix_relative_links(src_f.read_text("utf-8"))
                # Remove links to obid/ from root index.md
                content = re.sub(r"^.*obid/.*$\n?", "", content, flags=re.M)
                (lang_out / fname).write_text(content, encoding="utf-8")
                copied += 1

        for sub in PUBLIC_SUBDIRS:
            sub_src = lang_src / sub
            if not sub_src.exists():
                continue
            for md in sub_src.rglob("*.md"):
                rel = md.relative_to(lang_src)
                dest = lang_out / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                content = fix_frontmatter_bools(fix_relative_links(md.read_text("utf-8")))
                # Remove any accidental links to ../../datasets/ or obid/ that aren't in Starlight routes
                content = re.sub(r"\[([^\]]+)\]\((?:\.\./)+datasets/([^)]+)\)", r"`datasets/\2`", content)
                dest.write_text(content, encoding="utf-8")
                copied += 1

    print(f"Synced {copied} public bilingual Markdown pages into Starlight (OBID excluded).")


if __name__ == "__main__":
    main()
