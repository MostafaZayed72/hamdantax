<template>
  <div class="relative p-5 sm:p-10 rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-2xl shadow-slate-200/50 dark:shadow-none">
    <!-- إضاءة خافتة خلفية -->
    <div class="absolute -top-12 -right-12 w-48 h-48 bg-brand-500/10 rounded-full blur-2xl pointer-events-none"></div>

    <h3 class="text-2xl font-black text-slate-900 dark:text-white mb-2">Send A Message</h3>
    <p class="text-sm text-slate-600 dark:text-slate-400 mb-8">
      Fill out the form below and our tax experts will get back to you within 24 hours.
    </p>

    <form @submit.prevent="handleSubmit" class="space-y-5">
      <div>
        <label class="block text-xs font-bold uppercase tracking-wider text-slate-700 dark:text-slate-300 mb-2">
          Your Name *
        </label>
        <input
          v-model="form.name"
          type="text"
          required
          placeholder="e.g. John Smith"
          class="w-full px-4 py-3.5 rounded-xl bg-slate-50 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white placeholder-slate-400 focus:outline-none focus:border-brand-500 focus:ring-2 focus:ring-brand-500/20 transition text-sm sm:text-base"
        />
      </div>

      <div class="grid grid-cols-1 sm:grid-cols-2 gap-5">
        <div>
          <label class="block text-xs font-bold uppercase tracking-wider text-slate-700 dark:text-slate-300 mb-2">
            Email Address *
          </label>
          <input
            v-model="form.email"
            type="email"
            required
            placeholder="john@example.com"
            class="w-full px-4 py-3.5 rounded-xl bg-slate-50 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white placeholder-slate-400 focus:outline-none focus:border-brand-500 focus:ring-2 focus:ring-brand-500/20 transition text-sm sm:text-base"
          />
        </div>
        <div>
          <label class="block text-xs font-bold uppercase tracking-wider text-slate-700 dark:text-slate-300 mb-2">
            Phone Number
          </label>
          <input
            v-model="form.phone"
            type="tel"
            placeholder="786-244-5823"
            class="w-full px-4 py-3.5 rounded-xl bg-slate-50 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white placeholder-slate-400 focus:outline-none focus:border-brand-500 focus:ring-2 focus:ring-brand-500/20 transition text-sm sm:text-base"
          />
        </div>
      </div>

      <div>
        <label class="block text-xs font-bold uppercase tracking-wider text-slate-700 dark:text-slate-300 mb-2">
          Service Needed
        </label>
        <select
          v-model="form.service"
          class="w-full px-4 py-3.5 rounded-xl bg-slate-50 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white focus:outline-none focus:border-brand-500 focus:ring-2 focus:ring-brand-500/20 transition text-sm sm:text-base"
        >
          <option value="Tax Return Preparation">Tax Return Preparation Services</option>
          <option value="IRS / Sales Tax Representation">IRS / Sales Tax Representation</option>
          <option value="Accounting Services">Accounting Services</option>
          <option value="Consulting Services">Consulting Services</option>
          <option value="General Inquiry">General Financial Inquiry</option>
        </select>
      </div>

      <div>
        <label class="block text-xs font-bold uppercase tracking-wider text-slate-700 dark:text-slate-300 mb-2">
          Message *
        </label>
        <textarea
          v-model="form.message"
          rows="4"
          required
          placeholder="Describe your financial goals or questions..."
          class="w-full px-4 py-3.5 rounded-xl bg-slate-50 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white placeholder-slate-400 focus:outline-none focus:border-brand-500 focus:ring-2 focus:ring-brand-500/20 transition resize-none text-sm sm:text-base"
        ></textarea>
      </div>

      <!-- Optional TCPA-Compliant SMS Opt-In Consent -->
      <div class="flex items-start gap-3 pt-1">
        <input
          id="sms-consent-checkbox"
          v-model="form.smsConsent"
          type="checkbox"
          :required="false"
          class="mt-1 h-4 w-4 shrink-0 rounded border-slate-300 dark:border-slate-600 bg-slate-50 dark:bg-slate-800 text-brand-500 focus:ring-2 focus:ring-brand-500/30 cursor-pointer"
        />
        <label
          for="sms-consent-checkbox"
          class="text-xs sm:text-sm text-[#64748b] dark:text-slate-400 leading-relaxed cursor-pointer select-none"
        >
          I agree to receive informational and promotional SMS text messages from Beacon CPA's &amp; Tax Consultants regarding tax updates, reminders, and consultations. Message frequency varies. Message &amp; data rates may apply. Reply STOP to opt out or HELP for help. View our
          <NuxtLink
            to="/privacy-policy"
            class="text-brand-600 dark:text-brand-400 underline hover:text-brand-700 dark:hover:text-brand-300 font-medium"
          >Privacy Policy</NuxtLink>
          and
          <NuxtLink
            to="/terms-and-conditions"
            class="text-brand-600 dark:text-brand-400 underline hover:text-brand-700 dark:hover:text-brand-300 font-medium"
          >Terms &amp; Conditions</NuxtLink>.
        </label>
      </div>

      <p v-if="errorMessage" class="text-xs sm:text-sm text-rose-600 dark:text-rose-400 font-medium">
        {{ errorMessage }}
      </p>

      <button
        type="submit"
        :disabled="submitting"
        class="w-full py-4 rounded-xl bg-gradient-to-r from-brand-500 via-sky-500 to-brand-600 hover:from-brand-600 hover:to-sky-600 text-white font-extrabold text-base transition-all duration-300 shadow-xl shadow-brand-500/25 hover:shadow-brand-500/40 hover:-translate-y-0.5 disabled:opacity-70 flex items-center justify-center gap-2 cursor-pointer"
      >
        <span v-if="submitting">Sending Message...</span>
        <span v-else-if="submitted">Message Sent Successfully ✓</span>
        <span v-else>Send Message</span>
      </button>
    </form>
  </div>
</template>

<script setup lang="ts">
import { getLeadAttribution, trackGaEvent } from '~/plugins/analytics-attribution.client'

const { client, isConfigured } = useSupabase()

const form = ref({
  name: '',
  email: '',
  phone: '',
  service: 'Tax Return Preparation',
  message: '',
  smsConsent: false
})

const submitting = ref(false)
const submitted = ref(false)
const errorMessage = ref('')

const handleSubmit = async () => {
  submitting.value = true
  errorMessage.value = ''

  const submissionPayload = {
    name: form.value.name,
    email: form.value.email,
    phone: form.value.phone,
    service: form.value.service,
    message: form.value.message,
    smsConsent: Boolean(form.value.smsConsent)
  }

  const attr = getLeadAttribution()
  const sourceLabel = attr.utmSource
    ? `${attr.utmSource}${attr.utmMedium ? `/${attr.utmMedium}` : ''}`
    : attr.referrer

  const attributionNote = [
    `SMS Consent: ${submissionPayload.smsConsent ? 'Opted In' : 'Not Opted In'}`,
    `Source: ${sourceLabel}`,
    `Landing: ${attr.landingPage}`,
    attr.lastArticle ? `Last Article: ${attr.lastArticle}` : ''
  ]
    .filter(Boolean)
    .join(' | ')

  const attributionSummary = [
    `Source: ${sourceLabel}`,
    `Landing: ${attr.landingPage}`,
    attr.lastArticle ? `Last Article: ${attr.lastArticle}` : ''
  ]
    .filter(Boolean)
    .join(' | ')

  try {
    await $fetch('/api/contact', {
      method: 'POST',
      body: {
        ...submissionPayload,
        attribution: attributionSummary
      }
    })

    // Best-effort backup to Supabase if active (non-blocking)
    if (isConfigured && client) {
      client
        .from('bookings')
        .insert([
          {
            name: submissionPayload.name,
            email: submissionPayload.email,
            phone: submissionPayload.phone,
            service: submissionPayload.service,
            message: submissionPayload.message,
            notes: attributionNote,
            status: 'pending'
          }
        ])
        .then(() => {})
        .catch(() => {})
    }

    trackGaEvent('generate_lead', {
      event_category: 'contact_form',
      service: submissionPayload.service,
      lead_source: sourceLabel,
      landing_page: attr.landingPage,
      last_article: attr.lastArticle
    })

    submitted.value = true
    form.value = {
      name: '',
      email: '',
      phone: '',
      service: 'Tax Return Preparation',
      message: '',
      smsConsent: false
    }
    setTimeout(() => {
      submitted.value = false
    }, 5000)
  } catch (err: any) {
    console.error('Error submitting booking:', err)
    errorMessage.value = err.message || 'حدث خطأ أثناء إرسال الرسالة، يرجى المحاولة لاحقاً'
  } finally {
    submitting.value = false
  }
}
</script>
