export const getLocalBusinessSchema = () => ({
  '@context': 'https://schema.org',
  '@type': ['AccountingService', 'LocalBusiness'],
  '@id': 'https://hamdantax.com/#organization',
  name: "Beacon CPA's & Tax Consultants (Hamdan & Associates Inc)",
  alternateName: 'Hamdan Tax',
  url: 'https://hamdantax.com',
  logo: 'https://hamdantax.com/logo.png',
  image: 'https://hamdantax.com/logo.png',
  description:
    'Certified Public Accountants (CPAs), Enrolled Agents (EAs), and Tax Attorneys in Hallandale Beach, Florida providing tax preparation, IRS & Florida DOR sales tax audit representation, bookkeeping, and S-Corp advisory across South Florida and nationwide.',
  telephone: '+1-833-255-8291',
  email: 'Info@HamdanTax.com',
  priceRange: '$$',
  address: {
    '@type': 'PostalAddress',
    streetAddress: '800 SE 4th Ave, Suite 601',
    addressLocality: 'Hallandale Beach',
    addressRegion: 'FL',
    postalCode: '33009',
    addressCountry: 'US'
  },
  geo: {
    '@type': 'GeoCoordinates',
    latitude: 25.9812,
    longitude: -80.1484
  },
  hasMap: 'https://maps.google.com/?q=800+SE+4th+Ave+Suite+601+Hallandale+Beach+FL+33009',
  openingHoursSpecification: [
    {
      '@type': 'OpeningHoursSpecification',
      dayOfWeek: ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'],
      opens: '09:00',
      closes: '18:00'
    }
  ],
  areaServed: [
    { '@type': 'City', name: 'Hallandale Beach' },
    { '@type': 'City', name: 'Aventura' },
    { '@type': 'City', name: 'Hollywood' },
    { '@type': 'City', name: 'Sunny Isles Beach' },
    { '@type': 'City', name: 'Miami' },
    { '@type': 'City', name: 'Fort Lauderdale' },
    { '@type': 'City', name: 'Boca Raton' },
    { '@type': 'City', name: 'West Palm Beach' },
    { '@type': 'AdministrativeArea', name: 'Miami-Dade County, FL' },
    { '@type': 'AdministrativeArea', name: 'Broward County, FL' },
    { '@type': 'AdministrativeArea', name: 'Palm Beach County, FL' },
    { '@type': 'State', name: 'Florida' },
    { '@type': 'Country', name: 'United States' }
  ],
  knowsAbout: [
    'Tax Preparation',
    'S-Corp & LLC Tax Planning',
    'IRS Audit Representation',
    'Florida Sales and Use Tax Audit Defense (DR-15 / DR-840)',
    'Small Business Bookkeeping & Payroll',
    'Real Estate Tax Strategy & 1031 Exchanges'
  ]
})

export const getFaqSchema = (items: { question: string; answer: string }[]) => ({
  '@context': 'https://schema.org',
  '@type': 'FAQPage',
  mainEntity: items.map((item) => ({
    '@type': 'Question',
    name: item.question,
    acceptedAnswer: {
      '@type': 'Answer',
      text: item.answer
    }
  }))
})
