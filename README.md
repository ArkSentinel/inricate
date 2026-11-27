# Inricate

Official static website for **Inricate** and its macOS software products, hosted on GitHub Pages.

- **Live URL:** `https://arksentinel.github.io/inricate/`
- **Contact:** `inricate@gmail.com`

## Structure

```text
inricate/
├── index.html                  # English (US) home page
├── es/                         # Spanish localized pages
├── archivum/                   # Archivum – File Manager (EN)
│   ├── index.html
│   ├── support/index.html
│   └── privacy/index.html
├── assets/
│   ├── css/                    # tokens.css, base.css, components.css
│   ├── js/                     # catalog.js, main.js
│   ├── icons/                  # favicon.svg and official app icons
│   └── images/archivum/        # Optimized WebP screenshots
├── 404.html
├── robots.txt
├── sitemap.xml
└── .github/workflows/deploy.yml
```

## Local Preview

```sh
python3 -m http.server 8080
```

Then open `http://localhost:8080/`.

## Adding New Products

1. Add the product's official icon to `assets/icons/` and screenshots to `assets/images/<product>/`.
2. Register the product metadata in `assets/js/catalog.js`.
3. Create `<product>/index.html`, `<product>/support/index.html`, and `<product>/privacy/index.html` (plus their `/es/<product>/` counterparts) using the existing CSS classes in `assets/css/components.css`.
4. Add a `.product-card` entry on `index.html` and `es/index.html`.
5. Add the new URLs to `sitemap.xml`.
