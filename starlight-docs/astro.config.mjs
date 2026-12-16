import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

export default defineConfig({
  site: 'https://inricate.pages.dev',
  base: '/docs/bi',
  outDir: '../docs/bi',
  trailingSlash: 'always',
  integrations: [
    starlight({
      title: 'Decode BI Docs',
      description: 'Official bilingual technical documentation for Decode BI (Codename Prisma), Ravel DAX Engine, ETL M Engine, CLI, and MCP.',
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
            { label: 'Decode BI Product Page', translations: { es: 'Página de Decode BI' }, link: 'https://inricate.pages.dev/products/bi-studio/' },
            { label: 'Inricate Home', translations: { es: 'Inicio de Inricate' }, link: 'https://inricate.pages.dev/' },
          ],
        },
        {
          label: 'User Manual',
          translations: { es: 'Manual de usuario' },
          autogenerate: { directory: 'decode-bi' },
        },
        {
          label: 'Ravel DAX Reference',
          translations: { es: 'Referencia DAX de Ravel' },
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
        {
          label: 'Tutorials',
          translations: { es: 'Tutoriales' },
          autogenerate: { directory: 'tutorials' },
        },
      ],
    }),
  ],
});
