# Inricate Design System (`DESIGN.md`)

This document defines the visual architecture, tokens, typography, editorial composition, and accessibility rules for the Inricate corporate website and product portals, including the Business Intelligence product (`product.config.json`).

---

## 1. Design Philosophy & Anti-AI-Slop Rules

- **Editorial, technical, and corporate**: Designed for engineers, analysts, and enterprise buyers evaluating desktop software.
- **No AI Slop**: Zero neon glow, zero decorative gradients, zero glassmorphism, zero floating orbs/particles, zero auto-typing text, zero animated counters, zero decorative badges in every section, zero emojis, zero stock illustrations, and zero fake UI mockups.
- **Opaque surfaces & hairline borders**: Visual hierarchy relies on deliberate typographic scale, spacing rhythm, crisp `1px` borders, and real product screenshots.
- **Third-person institutional copy**: Objective, concise, technical, and free of hype or unverified claims.

---

## 2. Color Palette & Semantic Tokens

All tokens live in `assets/css/tokens.css` and support automatic `light` and `dark` themes (`prefers-color-scheme`) plus explicit theme switching where applicable.

| Token | Light Mode | Dark Mode | Role |
|---|---|---|---|
| `--bg` | `#ffffff` | `#0c0c0e` | Primary page background |
| `--bg-subtle` | `#f7f7f8` | `#141417` | Alternating editorial bands & table headers |
| `--bg-elevated` | `#ffffff` | `#18181b` | Elevated containers, panels, dropdowns |
| `--bg-code` | `#f2f2f5` | `#1f1f24` | Inline code and fenced code blocks |
| `--text` | `#141416` | `#f4f4f6` | Primary body & heading ink (>= 12:1 contrast) |
| `--text-secondary` | `#52525b` | `#a1a1aa` | Lead copy, captions, metadata (>= 5.7:1) |
| `--text-muted` | `#63636e` | `#8e8e98` | Tertiary labels, footer notes (>= 4.6:1) |
| `--border` | `#e4e4e7` | `#27272a` | Hairline dividers and table rules |
| `--border-strong` | `#d4d4d8` | `#3f3f46` | Interactive control borders & focus frames |
| `--accent` | `#1d53c2` | `#5b93ff` | Primary actions, active links, focus rings |
| `--accent-hover` | `#1643a3` | `#7aa8ff` | Hover state for primary actions |
| `--accent-text` | `#ffffff` | `#090b10` | Text on `--accent` backgrounds |
| `--status-success` | `#166534` | `#4ade80` | Verified / supported indicators |
| `--status-neutral` | `#52525b` | `#a1a1aa` | Pending / informational status |

---

## 3. Typography & Scale

- **Sans-serif**: `-apple-system, BlinkMacSystemFont, "SF Pro Text", "SF Pro Display", system-ui, "Segoe UI", Roboto, Helvetica, Arial, sans-serif`
- **Monospace**: `ui-monospace, "SF Mono", SFMono-Regular, Menlo, Monaco, Consolas, monospace`

| Role | Size | Line Height | Tracking | Weight |
|---|---|---|---|---|
| Hero H1 | `clamp(2rem, 4vw, 3rem)` | `1.12` | `-0.025em` | `700` |
| Page H1 | `clamp(1.75rem, 3vw, 2.35rem)` | `1.16` | `-0.02em` | `700` |
| Section H2 | `1.5rem` | `1.25` | `-0.015em` | `650` |
| Subsection H3 | `1.125rem` | `1.35` | `-0.01em` | `600` |
| Body | `1rem` (`16px`) | `1.62` | `0` | `400` |
| Lead | `1.125rem` | `1.58` | `0` | `400` |
| Technical Meta / Table | `0.875rem` (`14px`) | `1.5` | `0` | `400` / `500` |
| Code | `0.875rem` | `1.55` | `0` | `400` |

---

## 4. Layout, Grid, Spacing & Radii

- **Max container width**: `1040px` (`--container-max`), `1200px` for wide technical comparisons and product hero media (`--container-wide`).
- **Prose measure**: `720px` (`--prose-max`) for long-form reading.
- **Section rhythm**: `64px`–`80px` vertical padding on desktop, `40px`–`48px` on mobile, separated by `1px solid var(--border)` hairlines.
- **Radii**: `--radius-sm: 6px` (buttons, inputs, code), `--radius-md: 10px` (panels, tables), `--radius-lg: 14px` (screenshot frames). No pill-shaped (`9999px`) primary buttons.

---

## 5. Components & Content Presentation

- **Navigation**: Sticky `60px` top bar (`--bg-nav` opaque/subtle), brand mark + wordmark, 4–5 top-level links (`Home`, `Apps`, `Docs`, `Support`, language switcher `ES`/`EN`), and a product sub-navigation bar on product pages.
- **Buttons**: Rectangular with `6px` radius. Primary (`--accent` fill, `--accent-text` ink), Secondary (`1px solid var(--border-strong)`, `--bg-elevated`). Disabled/pending releases render with `aria-disabled="true"` and explicit status text.
- **Tables**: Full-width with `overflow-x: auto` wrapper for mobile, `1px solid var(--border)` horizontal rules, subtle `--bg-subtle` header, tabular numerals (`font-variant-numeric: tabular-nums`).
- **Code Blocks**: `--bg-code` surface, `1px solid var(--border)`, monospace font, horizontal scroll, copy button in Starlight.
- **Screenshots**: Real macOS captures only, displayed at native aspect ratio inside a crisp `1px solid var(--border)` frame (`--radius-lg`), `loading="eager"` for hero image and `loading="lazy"` below the fold, with explicit `width` and `height` attributes and descriptive `alt` text.

---

## 6. Accessibility & Responsive Behavior

- **WCAG 2.2 AA**: Minimum `4.5:1` text contrast, `3:1` UI/border contrast.
- **Keyboard navigation**: Visible `2px solid var(--accent)` focus-visible outline with `2px` offset on all interactive elements; skip-to-content link at top of every page.
- **Motion**: `prefers-reduced-motion: reduce` disables all transitions.
- **Breakpoints**: Mobile-first down to `375px` (single column, collapsible nav drawer), tablet `768px`, desktop `1024px`–`1920px` (zero horizontal overflow).
