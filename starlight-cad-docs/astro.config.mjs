import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

export default defineConfig({
  site: 'https://inricate.xyz',
  base: '/docs/cad',
  outDir: '../docs/cad',
  trailingSlash: 'always',
  integrations: [
    starlight({
      title: 'CADecode Docs',
      description: 'Official bilingual technical documentation for CADecode (Codename PLANO): 2D drafting, DXF interchange, CLI, and MCP.',
      defaultLocale: 'en',
      locales: {
        en: { label: 'English', lang: 'en' },
        es: { label: 'Español', lang: 'es' },
      },
      customCss: ['./src/styles/inricate-starlight.css'],
      head: [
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
            { label: 'Introduction', translations: { es: 'Introducción' }, link: '/' },
            { label: 'Getting Started', translations: { es: 'Primeros pasos' }, link: '/getting-started/' },
            { label: 'CADecode Product Page', translations: { es: 'Página de CADecode' }, link: 'https://inricate.xyz/products/cadecode/' },
            { label: 'Inricate Home', translations: { es: 'Inicio de Inricate' }, link: 'https://inricate.xyz/' },
          ],
        },
        {
          label: 'Drafting & Interchange',
          translations: { es: 'Dibujo e Intercambio' },
          items: [
            { label: 'DXF & DWG Policy', translations: { es: 'Política DXF y DWG' }, link: '/dxf-interchange/' },
            { label: 'Commands & Shortcuts', translations: { es: 'Comandos y Atajos' }, link: '/commands-and-shortcuts/' },
            { label: 'Parametric Constraints', translations: { es: 'Restricciones Paramétricas' }, link: '/parametric-constraints/' },
          ],
        },
        {
          label: 'Automation & Support',
          translations: { es: 'Automatización y Soporte' },
          items: [
            { label: 'CLI & MCP Server', translations: { es: 'CLI y Servidor MCP' }, link: '/cli-and-mcp/' },
            { label: 'Licensing', translations: { es: 'Licenciamiento' }, link: '/licensing/' },
            { label: 'Support & Boundaries', translations: { es: 'Soporte y Límites' }, link: '/support/' },
          ],
        },
      ],
    }),
  ],
});
