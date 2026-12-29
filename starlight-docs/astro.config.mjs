import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

export default defineConfig({
  site: 'https://inricate.xyz',
  base: '/docs/bi',
  outDir: '../docs/bi',
  trailingSlash: 'always',
  integrations: [
    starlight({
      title: 'Decode BI Docs',
      description: 'Official bilingual documentation for Decode BI: guided tutorials, user manual, and reference for Ravel DAX, ETL, CLI, and MCP.',
      defaultLocale: 'en',
      locales: {
        en: { label: 'English', lang: 'en' },
        es: { label: 'Español', lang: 'es' },
      },
      customCss: ['./src/styles/inricate-starlight.css'],
      head: [
        {
          tag: 'script',
          attrs: { src: '/docs/bi/mermaid-init.js', defer: true },
        },
        {
          tag: 'script',
          attrs: { src: '/docs/bi/docs-a11y.js', defer: true },
        },
        {
          tag: 'meta',
          attrs: { name: 'robots', content: 'index, follow, max-image-preview:large' },
        },
      ],
      pagefind: true,
      lastUpdated: true,
      sidebar: [
        {
          label: 'Overview',
          translations: { es: 'Descripción general' },
          items: [
            { label: 'Home', translations: { es: 'Inicio' }, link: '/' },
            { label: 'Glossary', translations: { es: 'Glosario' }, link: '/glossary/' },
            { label: 'Decode BI Product Page', translations: { es: 'Página de Decode BI' }, link: 'https://inricate.xyz/products/decode-bi/' },
            { label: 'What\'s new', translations: { es: 'Novedades' }, link: 'https://inricate.xyz/products/decode-bi/changelog/' },
            { label: 'Pricing & download', translations: { es: 'Precios y descarga' }, link: 'https://inricate.xyz/products/decode-bi/download/' },
            { label: 'Inricate Home', translations: { es: 'Inicio de Inricate' }, link: 'https://inricate.xyz/' },
          ],
        },
        {
          label: 'Guided Tutorials',
          translations: { es: 'Tutoriales guiados' },
          autogenerate: { directory: 'tutorials' },
        },
        {
          label: 'User Manual',
          translations: { es: 'Manual de usuario' },
          items: [
            'decode-bi',
            'decode-bi/getting-started',
            'decode-bi/platforms',
            'decode-bi/projects',
            'decode-bi/connectors',
            'decode-bi/etl-editor',
            'decode-bi/semantic-modeling',
            'decode-bi/filtering-interactions',
            'decode-bi/exporting',
            'decode-bi/interoperability',
            'decode-bi/settings',
            'decode-bi/security',
            'decode-bi/governance',
            'decode-bi/versioning',
            'decode-bi/shortcuts',
            'decode-bi/troubleshooting',
            'decode-bi/support',
            'decode-bi/licensing',
          ],
        },
        {
          label: 'Reference',
          translations: { es: 'Referencia' },
          collapsed: true,
          items: [
            {
              label: 'Visualizations',
              translations: { es: 'Visualizaciones' },
              collapsed: true,
              autogenerate: { directory: 'decode-bi/visualizations' },
            },
            {
              label: 'Ravel DAX',
              translations: { es: 'Ravel DAX' },
              collapsed: true,
              autogenerate: { directory: 'ravel' },
            },
            {
              label: 'ETL & Power Query M',
              translations: { es: 'ETL y Power Query M' },
              collapsed: true,
              autogenerate: { directory: 'etl' },
            },
            {
              label: 'Developers (CLI / MCP / SDK)',
              translations: { es: 'Desarrolladores (CLI / MCP / SDK)' },
              collapsed: true,
              autogenerate: { directory: 'developers' },
            },
          ],
        },
      ],
    }),
  ],
});
