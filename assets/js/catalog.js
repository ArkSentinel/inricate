/**
 * Inricate Product Catalog Registry
 *
 * Centralizes metadata for published products so new applications
 * (e.g., Comet, Atlas, FixDate, Prisma) can be registered cleanly
 * once authorized for public release.
 */
window.INRICATE_CATALOG = [
  {
    id: 'archivum',
    name: 'Archivum',
    commercialName: 'Archivum – File Manager',
    platform: 'macOS 14.0+',
    status: 'pending-store',
    url: {
      en: 'archivum/',
      es: 'es/archivum/'
    },
    supportUrl: {
      en: 'archivum/support/',
      es: 'es/archivum/support/'
    },
    privacyUrl: {
      en: 'archivum/privacy/',
      es: 'es/archivum/privacy/'
    },
    icon: 'assets/icons/archivum-icon.webp'
  }
];
