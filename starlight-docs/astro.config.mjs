import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

export default defineConfig({
  site: 'https://arksentinel.github.io',
  base: '/inricate/docs/bi',
  outDir: '../docs/bi',
  trailingSlash: 'always',
  integrations: [
    starlight({
      title: 'Inricate BI Studio Docs',
      description: 'Official bilingual technical documentation for Inricate BI Studio (Codename Prisma), Ravel DAX Engine, ETL M Engine, CLI, and MCP.',
      defaultLocale: 'en',
      locales: {
        en: { label: 'English', lang: 'en' },
        es: { label: 'Español', lang: 'es' },
      },
      customCss: ['./src/styles/inricate-starlight.css'],
      pagefind: true,
      lastUpdated: true,
      sidebar: [
        {
          label: 'Overview',
          translations: { es: 'Descripción general' },
          items: [
            { label: 'Home', translations: { es: 'Inicio' }, link: '/' },
            { label: 'Glossary', translations: { es: 'Glosario' }, link: '/glossary/' },
          ],
        },
        {
          label: 'User Manual',
          translations: { es: 'Manual de usuario' },
          autogenerate: { directory: 'prisma' },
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
