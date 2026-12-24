// https://nuxt.com/docs/api/configuration/nuxt-config
export default defineNuxtConfig({
  compatibilityDate: '2025-07-15',
  devtools: { enabled: true },

  runtimeConfig: {
    resendApiKey: process.env.RESEND_API_KEY || '',
    public: {
      supabaseUrl: process.env.NUXT_PUBLIC_SUPABASE_URL || process.env.SUPABASE_URL || '',
      supabaseKey: process.env.NUXT_PUBLIC_SUPABASE_KEY || process.env.SUPABASE_KEY || '',
      gaMeasurementId: 'G-9KL5DLWRNM'
    }
  },

  modules: [
    '@nuxtjs/tailwindcss',
    '@nuxt/image',
    '@nuxtjs/color-mode',
    '@nuxtjs/google-fonts'
  ],

  googleFonts: {
    families: {
      Tajawal: [200, 300, 400, 500, 700, 800, 900]
    },
    display: 'swap',
    download: true
  },

  colorMode: {
    classSuffix: '',
    preference: 'system',
    fallback: 'light'
  },

  css: [
    '~/assets/css/main.css',
    'aos/dist/aos.css'
  ],

  app: {
    head: {
      htmlAttrs: {
        lang: 'en',
        dir: 'ltr'
      },
      title: "Beacon CPA's & Tax Consultants | CPA & Tax Advisory in Hallandale Beach, FL",
      link: [
        { rel: 'icon', type: 'image/png', href: '/logo.png' },
        { rel: 'apple-touch-icon', href: '/logo.png' }
      ],
      meta: [
        { charset: 'utf-8' },
        { name: 'viewport', content: 'width=device-width, initial-scale=1' },
        { name: 'google-site-verification', content: 'YbNwVDSAJfCdoy2fCX5dWowzgyu5ZiL5tN9l5Y3uvzk' },
        { name: 'description', content: "Beacon CPA's & Tax Consultants at 800 SE 4th Ave, Suite 601, Hallandale Beach, FL 33009. Tax preparation, IRS & Florida sales tax audit representation, accounting, and business consulting." },
        
        // Open Graph / Facebook / WhatsApp Meta Tags
        { property: 'og:type', content: 'website' },
        { property: 'og:site_name', content: "Beacon CPA's & Tax Consultants" },
        { property: 'og:title', content: "Beacon CPA's & Tax Consultants | CPA & Tax Advisory in Hallandale Beach, FL" },
        { property: 'og:description', content: "Beacon CPA's & Tax Consultants at 800 SE 4th Ave, Suite 601, Hallandale Beach, FL 33009. Tax preparation, IRS representation, accounting, and financial consulting." },
        { property: 'og:image', content: 'https://www.beaconcpa.net/logo.png' },
        { property: 'og:image:secure_url', content: 'https://www.beaconcpa.net/logo.png' },
        { property: 'og:image:type', content: 'image/png' },
        { property: 'og:image:width', content: '1200' },
        { property: 'og:image:height', content: '630' },
        { property: 'og:image:alt', content: "Beacon CPA's & Tax Consultants - Hallandale Beach, FL" },
        { property: 'og:url', content: 'https://www.beaconcpa.net/' },

        // Twitter Card Meta Tags
        { name: 'twitter:card', content: 'summary_large_image' },
        { name: 'twitter:title', content: "Beacon CPA's & Tax Consultants | CPA & Tax Advisory in Hallandale Beach, FL" },
        { name: 'twitter:description', content: "Beacon CPA's & Tax Consultants in Hallandale Beach, FL. Expert tax preparation, IRS representation, accounting, and financial consulting." },
        { name: 'twitter:image', content: 'https://www.beaconcpa.net/logo.png' }
      ],
      script: [
        {
          src: 'https://www.googletagmanager.com/gtag/js?id=G-9KL5DLWRNM',
          async: true
        },
        {
          innerHTML: "window.dataLayer = window.dataLayer || []; function gtag(){dataLayer.push(arguments);} gtag('js', new Date()); gtag('config', 'G-9KL5DLWRNM');"
        }
      ]
    }
  }
})
