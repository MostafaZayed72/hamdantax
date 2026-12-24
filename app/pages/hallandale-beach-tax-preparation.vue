<template>
  <div class="py-12">
    <!-- Hero Section -->
    <section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 mb-20 text-center" data-aos="fade-up">
      <span class="inline-block px-4 py-1.5 rounded-full text-xs font-bold uppercase tracking-wider bg-brand-50 dark:bg-brand-950/60 text-brand-600 dark:text-brand-300 border border-brand-500/20 mb-4">
        HALLANDALE BEACH, FL • 33009
      </span>
      <h1 class="text-4xl sm:text-6xl font-black text-slate-900 dark:text-white leading-tight mb-6">
        Tax Preparation &amp; CPA Services in
        <br />
        <span class="bg-gradient-to-r from-brand-600 via-sky-500 to-blue-600 dark:from-brand-300 dark:via-sky-400 dark:to-blue-300 bg-clip-text text-transparent">
          Hallandale Beach, FL
        </span>
      </h1>
      <p class="text-lg sm:text-xl text-slate-600 dark:text-slate-300 max-w-3xl mx-auto leading-relaxed mb-8">
        <strong>Beacon CPA's &amp; Tax Consultants</strong> provides licensed CPA tax preparation, IRS &amp; Florida sales tax audit defense, S-Corp advisory, and full-service accounting from our office at <strong>800 SE 4th Ave, Suite 601, Hallandale Beach, FL 33009</strong>.
      </p>

      <div class="flex flex-col sm:flex-row items-center justify-center gap-4">
        <NuxtLink
          to="/contact-us"
          class="w-full sm:w-auto px-8 py-4 rounded-xl bg-gradient-to-r from-brand-500 to-sky-500 hover:from-brand-600 hover:to-sky-600 text-white font-extrabold text-sm transition shadow-lg shadow-brand-500/25"
        >
          Schedule a Free Consultation
        </NuxtLink>
        <a
          href="tel:833-255-8291"
          class="w-full sm:w-auto px-8 py-4 rounded-xl border border-slate-300 dark:border-slate-700 hover:border-brand-500 font-bold text-sm text-slate-800 dark:text-slate-200 transition"
        >
          📞 Call 833-255-8291
        </a>
      </div>
    </section>

    <!-- Local Services Grid -->
    <section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 mb-24">
      <SectionHeader
        badge="LOCAL CPA SOLUTIONS"
        title="Comprehensive Tax & Accounting Services in Hallandale Beach"
        subtitle="Tailored support for South Florida business owners, real estate investors, medical practices, hospitality groups, and individuals."
      />

      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
        <div class="p-8 rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-lg hover:border-brand-500/50 transition" data-aos="fade-up" data-aos-delay="100">
          <div class="text-3xl mb-4">📑</div>
          <h2 class="text-xl font-black text-slate-900 dark:text-white mb-3">
            Individual &amp; Business Tax Preparation
          </h2>
          <p class="text-sm text-slate-600 dark:text-slate-400 leading-relaxed">
            Accurate federal and multi-state tax return preparation (Forms 1040, 1120-S, 1065, 1120) designed to maximize deductions while maintaining full IRS compliance.
          </p>
        </div>

        <div class="p-8 rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-lg hover:border-brand-500/50 transition" data-aos="fade-up" data-aos-delay="200">
          <div class="text-3xl mb-4">⚖️</div>
          <h2 class="text-xl font-black text-slate-900 dark:text-white mb-3">
            IRS &amp; Florida Sales Tax Audit Defense
          </h2>
          <p class="text-sm text-slate-600 dark:text-slate-400 leading-relaxed">
            Direct representation before the IRS and the Florida Department of Revenue (DR-15 &amp; DR-840 audits), including notice resolution, penalty abatement, and assessment appeals.
          </p>
        </div>

        <div class="p-8 rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-lg hover:border-brand-500/50 transition" data-aos="fade-up" data-aos-delay="300">
          <div class="text-3xl mb-4">🏢</div>
          <h2 class="text-xl font-black text-slate-900 dark:text-white mb-3">
            S-Corp &amp; LLC Tax Planning
          </h2>
          <p class="text-sm text-slate-600 dark:text-slate-400 leading-relaxed">
            Year-round entity structuring, Form 2553 S-Corp elections, reasonable W-2 compensation analysis, and quarterly estimated tax planning to reduce self-employment taxes.
          </p>
        </div>

        <div class="p-8 rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-lg hover:border-brand-500/50 transition" data-aos="fade-up" data-aos-delay="100">
          <div class="text-3xl mb-4">💼</div>
          <h2 class="text-xl font-black text-slate-900 dark:text-white mb-3">
            Bookkeeping &amp; Payroll Management
          </h2>
          <p class="text-sm text-slate-600 dark:text-slate-400 leading-relaxed">
            Clean monthly bank reconciliations, financial statements, payroll processing, and 1099-NEC contractor compliance so your books are always audit-ready.
          </p>
        </div>

        <div class="p-8 rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-lg hover:border-brand-500/50 transition" data-aos="fade-up" data-aos-delay="200">
          <div class="text-3xl mb-4">🍽️</div>
          <h2 class="text-xl font-black text-slate-900 dark:text-white mb-3">
            Hospitality, Retail &amp; Real Estate CPAs
          </h2>
          <p class="text-sm text-slate-600 dark:text-slate-400 leading-relaxed">
            Specialized tax and accounting strategies for South Florida restaurants, retail businesses, medical practices, and real estate investors (1031 exchanges &amp; cost segregation).
          </p>
        </div>

        <div class="p-8 rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-lg hover:border-brand-500/50 transition" data-aos="fade-up" data-aos-delay="300">
          <div class="text-3xl mb-4">📍</div>
          <h2 class="text-xl font-black text-slate-900 dark:text-white mb-3">
            South Florida Cities We Serve
          </h2>
          <p class="text-sm text-slate-600 dark:text-slate-400 leading-relaxed">
            Conveniently located in Hallandale Beach, serving Aventura, Hollywood, Sunny Isles Beach, Miami, Fort Lauderdale, Boca Raton, Miami-Dade, Broward, and Palm Beach County.
          </p>
        </div>
      </div>
    </section>

    <!-- Local Office & Contact Form -->
    <section class="py-16 bg-slate-100/60 dark:bg-slate-900/40">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="grid grid-cols-1 lg:grid-cols-12 gap-12 items-start">
          <div class="lg:col-span-5 space-y-6" data-aos="fade-right">
            <span class="inline-block px-4 py-1.5 rounded-full text-xs font-bold uppercase tracking-wider bg-brand-50 dark:bg-brand-950/60 text-brand-600 dark:text-brand-300 border border-brand-500/20">
              OUR HALLANDALE BEACH OFFICE
            </span>
            <h2 class="text-3xl font-black text-slate-900 dark:text-white leading-tight">
              Beacon CPA's &amp; Tax Consultants
            </h2>
            <p class="text-slate-600 dark:text-slate-300 text-sm sm:text-base leading-relaxed">
              Meet with our CPAs, Enrolled Agents, and Tax Attorneys in person at our Hallandale Beach office or schedule a secure virtual consultation anywhere in Florida or the US.
            </p>

            <div class="p-6 rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 space-y-4">
              <div>
                <div class="text-xs font-bold uppercase text-slate-400">Address</div>
                <a
                  href="https://maps.google.com/?q=800+SE+4th+Ave+Suite+601+Hallandale+Beach+FL+33009"
                  target="_blank"
                  rel="noopener noreferrer"
                  class="text-base font-bold text-slate-900 dark:text-white hover:text-brand-500 transition block mt-0.5"
                >
                  800 SE 4th Ave, Suite 601<br />
                  Hallandale Beach, FL 33009
                </a>
              </div>
              <div>
                <div class="text-xs font-bold uppercase text-slate-400">Phone</div>
                <a href="tel:833-255-8291" class="text-base font-bold text-slate-900 dark:text-white hover:text-brand-500 transition block mt-0.5">
                  833-255-8291
                </a>
              </div>
              <div>
                <div class="text-xs font-bold uppercase text-slate-400">Email</div>
                <a href="mailto:Info@HamdanTax.com" class="text-base font-bold text-slate-900 dark:text-white hover:text-brand-500 transition block mt-0.5">
                  Info@HamdanTax.com
                </a>
              </div>
              <div>
                <div class="text-xs font-bold uppercase text-slate-400">Hours</div>
                <div class="text-sm font-medium text-slate-700 dark:text-slate-300 mt-0.5">
                  Monday – Friday: 9:00 AM – 6:00 PM
                </div>
              </div>
            </div>
          </div>

          <div class="lg:col-span-7" data-aos="fade-left">
            <ContactForm />
          </div>
        </div>
      </div>
    </section>

    <!-- FAQs -->
    <section class="py-20 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <SectionHeader
        badge="LOCAL FAQS"
        title="Hallandale Beach Tax Preparation FAQs"
        subtitle="Common questions from South Florida business owners and residents."
      />
      <FaqAccordion :items="localFaq" />
    </section>
  </div>
</template>

<script setup lang="ts">
const localFaq = [
  {
    question: 'Where is Beacon CPA\'s & Tax Consultants located in Hallandale Beach?',
    answer: 'Our office is located at 800 SE 4th Ave, Suite 601, Hallandale Beach, FL 33009, just minutes from Aventura, Hollywood, and Sunny Isles Beach.'
  },
  {
    question: 'Do you handle both personal and business tax returns in Florida?',
    answer: 'Yes. We prepare individual Form 1040 returns as well as business returns for S-Corps (1120-S), Partnerships (1065), C-Corps (1120), and LLCs.'
  },
  {
    question: 'Can you represent my business in a Florida Department of Revenue sales tax audit?',
    answer: 'Yes. Our CPAs, Enrolled Agents, and Tax Attorneys represent South Florida businesses in Florida DOR sales and use tax audits (DR-840 / DR-15) and IRS examinations.'
  },
  {
    question: 'How do I book an appointment at your Hallandale Beach office?',
    answer: 'Call us at 833-255-8291 or submit the consultation form on this page to schedule an in-person or virtual meeting.'
  }
]

useSeoMeta({
  title: "Hallandale Beach Tax Preparation & CPA | Beacon CPA's & Tax Consultants",
  description:
    "Tax preparation, IRS & Florida sales tax audit representation, S-Corp planning, and bookkeeping at 800 SE 4th Ave, Suite 601, Hallandale Beach, FL 33009. Call Beacon CPA's & Tax Consultants at 833-255-8291.",
  ogTitle: "Hallandale Beach Tax Preparation & CPA | Beacon CPA's & Tax Consultants",
  ogDescription:
    "Trusted CPAs, EAs & Tax Attorneys at 800 SE 4th Ave, Suite 601, Hallandale Beach, FL 33009 serving Aventura, Hollywood, Miami & Fort Lauderdale.",
  ogUrl: 'https://www.beaconcpa.net/hallandale-beach-tax-preparation',
  ogType: 'website',
  twitterCard: 'summary_large_image'
})

useHead({
  link: [{ rel: 'canonical', href: 'https://www.beaconcpa.net/hallandale-beach-tax-preparation' }],
  meta: [
    { name: 'geo.region', content: 'US-FL' },
    { name: 'geo.placename', content: 'Hallandale Beach' },
    { name: 'geo.position', content: '25.9812;-80.1484' },
    { name: 'ICBM', content: '25.9812, -80.1484' }
  ],
  script: [
    {
      type: 'application/ld+json',
      innerHTML: JSON.stringify(getLocalBusinessSchema())
    },
    {
      type: 'application/ld+json',
      innerHTML: JSON.stringify(getFaqSchema(localFaq))
    }
  ]
})
</script>
