export interface LeadAttribution {
  landingPage: string
  referrer: string
  utmSource: string
  utmMedium: string
  utmCampaign: string
  lastArticle: string
}

const ATTRIBUTION_KEY = 'hamdantax_attribution'
const LAST_ARTICLE_KEY = 'hamdantax_last_article'

export const getLeadAttribution = (): LeadAttribution => {
  if (!import.meta.client) {
    return {
      landingPage: '',
      referrer: '',
      utmSource: '',
      utmMedium: '',
      utmCampaign: '',
      lastArticle: ''
    }
  }

  let parsed: Partial<LeadAttribution> = {}
  try {
    const raw = sessionStorage.getItem(ATTRIBUTION_KEY)
    if (raw) parsed = JSON.parse(raw)
  } catch {
    // Ignore storage parse errors
  }

  return {
    landingPage: parsed.landingPage || window.location.pathname,
    referrer: parsed.referrer || document.referrer || 'Direct',
    utmSource: parsed.utmSource || '',
    utmMedium: parsed.utmMedium || '',
    utmCampaign: parsed.utmCampaign || '',
    lastArticle: sessionStorage.getItem(LAST_ARTICLE_KEY) || ''
  }
}

export const trackGaEvent = (eventName: string, params: Record<string, unknown> = {}) => {
  if (!import.meta.client) return
  const w = window as unknown as { gtag?: (...args: unknown[]) => void }
  if (typeof w.gtag === 'function') {
    w.gtag('event', eventName, params)
  }
}

export default defineNuxtPlugin(() => {
  const router = useRouter()

  const initAttribution = () => {
    try {
      if (!sessionStorage.getItem(ATTRIBUTION_KEY)) {
        const params = new URLSearchParams(window.location.search)
        const data: Partial<LeadAttribution> = {
          landingPage: window.location.pathname + window.location.search,
          referrer: document.referrer || 'Direct',
          utmSource: params.get('utm_source') || '',
          utmMedium: params.get('utm_medium') || '',
          utmCampaign: params.get('utm_campaign') || ''
        }
        sessionStorage.setItem(ATTRIBUTION_KEY, JSON.stringify(data))
      }

      if (window.location.pathname.startsWith('/blog/')) {
        sessionStorage.setItem(LAST_ARTICLE_KEY, window.location.pathname)
      }
    } catch {
      // Ignore storage errors in private browsing
    }
  }

  initAttribution()

  router.afterEach((to) => {
    try {
      if (to.path.startsWith('/blog/')) {
        sessionStorage.setItem(LAST_ARTICLE_KEY, to.path)
      }
    } catch {
      // Ignore storage errors
    }

    const config = useRuntimeConfig()
    const gaId = (config.public as { gaMeasurementId?: string }).gaMeasurementId
    const w = window as unknown as { gtag?: (...args: unknown[]) => void }
    if (gaId && typeof w.gtag === 'function') {
      w.gtag('config', gaId, { page_path: to.fullPath })
    }
  })

  // Track phone and WhatsApp CTA clicks across all pages and articles
  document.addEventListener('click', (event) => {
    const target = event.target as HTMLElement | null
    const anchor = target?.closest('a') as HTMLAnchorElement | null
    if (!anchor) return

    const href = anchor.getAttribute('href') || ''
    if (href.startsWith('tel:')) {
      trackGaEvent('phone_click', {
        event_category: 'lead_engagement',
        phone_number: href.replace('tel:', ''),
        page_path: window.location.pathname,
        last_article: sessionStorage.getItem(LAST_ARTICLE_KEY) || ''
      })
    } else if (href.includes('wa.me')) {
      trackGaEvent('whatsapp_click', {
        event_category: 'lead_engagement',
        page_path: window.location.pathname,
        last_article: sessionStorage.getItem(LAST_ARTICLE_KEY) || ''
      })
    }
  })
})
