<template>
  <div class="py-12">
    <!-- رأس صفحة المدونة -->
    <section class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 mb-16 text-center" data-aos="fade-up">
      <span class="inline-block px-4 py-1.5 rounded-full text-xs font-bold uppercase tracking-wider bg-brand-50 dark:bg-brand-950/60 text-brand-600 dark:text-brand-300 border border-brand-500/20 mb-4">
        ARTICLE & NEWS
      </span>
      <h1 class="text-4xl sm:text-6xl font-black text-slate-900 dark:text-white leading-tight mb-6">
        Tax Insights & Financial Strategies
      </h1>
      <p class="text-lg sm:text-xl text-slate-600 dark:text-slate-300 max-w-3xl mx-auto leading-relaxed mb-8">
        We specialize in providing comprehensive financial advice and actionable insights tailored to help businesses and individuals thrive.
      </p>

      <!-- شريط البحث والفلترة -->
      <div class="max-w-md mx-auto">
        <div class="relative">
          <input
            v-model="searchQuery"
            type="text"
            placeholder="Search articles & topics..."
            class="w-full px-5 py-3.5 pl-11 rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 text-slate-900 dark:text-white placeholder-slate-400 focus:outline-none focus:border-brand-500 focus:ring-2 focus:ring-brand-500/20 shadow-md transition"
          />
          <svg class="w-5 h-5 text-slate-400 absolute left-4 top-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/>
          </svg>
        </div>
      </div>
    </section>

    <!-- شبكة المقالات 3D Grid -->
    <section ref="articlesSection" class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 mb-24">
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
        <article
          v-for="(post, index) in paginatedPosts"
          :key="post.slug"
          class="rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 overflow-hidden shadow-xl hover:shadow-2xl hover:border-brand-500/50 transition-all duration-300 hover:-translate-y-2 flex flex-col group"
          data-aos="fade-up"
          :data-aos-delay="(index % 3) * 100"
        >
          <!-- صورة المقال -->
          <div class="relative h-56 overflow-hidden bg-slate-800">
            <img
              :src="post.image"
              :alt="post.title"
              class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
            />
            <div class="absolute inset-0 bg-gradient-to-t from-slate-950/80 via-transparent to-transparent"></div>
            <div class="absolute bottom-4 left-4 right-4 flex items-center justify-between text-xs text-white font-medium">
              <span class="px-3 py-1 rounded-full bg-brand-500/90 backdrop-blur font-bold">
                {{ post.category }}
              </span>
              <span class="bg-black/40 backdrop-blur px-2.5 py-1 rounded-md">
                {{ post.readTime }}
              </span>
            </div>
          </div>

          <!-- تفاصيل المقال -->
          <div class="p-6 sm:p-7 flex-1 flex flex-col justify-between space-y-5">
            <div class="space-y-3">
              <div class="text-xs text-slate-500 dark:text-slate-400 font-semibold">
                {{ post.date }} • By {{ post.author }}
              </div>
              <h2 class="text-xl font-black text-slate-900 dark:text-white group-hover:text-brand-500 dark:group-hover:text-brand-400 transition-colors leading-snug">
                <NuxtLink :to="`/blog/${post.slug}`">{{ post.title }}</NuxtLink>
              </h2>
              <p class="text-slate-600 dark:text-slate-300 text-sm leading-relaxed line-clamp-3">
                {{ post.excerpt }}
              </p>
            </div>

            <div class="pt-4 border-t border-slate-100 dark:border-slate-800 flex items-center justify-between">
              <NuxtLink
                :to="`/blog/${post.slug}`"
                class="inline-flex items-center gap-2 font-bold text-sm text-brand-500 hover:text-brand-600 group-hover:gap-3 transition-all"
              >
                <span>Read Full Article</span>
                <span>→</span>
              </NuxtLink>
            </div>
          </div>
        </article>
      </div>

      <!-- حالة عدم وجود نتائج -->
      <div v-if="filteredPosts.length === 0" class="text-center py-16 text-slate-500">
        <p class="text-lg">No articles found matching "{{ searchQuery }}".</p>
      </div>

      <!-- شريط الترقيم Pagination (١٢ مقالة في كل صفحة) -->
      <nav
        v-if="filteredPosts.length > 0"
        aria-label="Blog Pagination"
        class="mt-14 pt-8 border-t border-slate-200 dark:border-slate-800 flex flex-col sm:flex-row items-center justify-between gap-4"
      >
        <p class="text-sm text-slate-500 dark:text-slate-400 font-medium">
          Showing
          <span class="font-bold text-slate-900 dark:text-white">{{ rangeStart }}–{{ rangeEnd }}</span>
          of
          <span class="font-bold text-slate-900 dark:text-white">{{ filteredPosts.length }}</span>
          articles
          <span class="text-slate-400 dark:text-slate-500">• Page {{ currentPage }} of {{ totalPages }}</span>
        </p>

        <div class="flex items-center gap-2">
          <button
            type="button"
            :disabled="currentPage <= 1"
            @click="goToPage(currentPage - 1)"
            class="px-4 py-2.5 rounded-xl text-sm font-bold border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 text-slate-700 dark:text-slate-200 hover:border-brand-500 hover:text-brand-600 dark:hover:text-brand-400 disabled:opacity-40 disabled:cursor-not-allowed disabled:hover:border-slate-200 dark:disabled:hover:border-slate-800 transition cursor-pointer"
          >
            ← Previous
          </button>

          <template v-for="(item, idx) in visiblePages" :key="`${item}-${idx}`">
            <span
              v-if="item === '...'"
              class="px-2 py-2 text-sm font-bold text-slate-400 select-none"
            >
              …
            </span>
            <button
              v-else
              type="button"
              :aria-current="item === currentPage ? 'page' : undefined"
              @click="goToPage(item)"
              :class="[
                'min-w-[42px] h-[42px] px-3 rounded-xl text-sm font-bold border transition cursor-pointer',
                item === currentPage
                  ? 'bg-brand-500 border-brand-500 text-white shadow-md shadow-brand-500/25'
                  : 'bg-white dark:bg-slate-900 border-slate-200 dark:border-slate-800 text-slate-700 dark:text-slate-300 hover:border-brand-500 hover:text-brand-600 dark:hover:text-brand-400'
              ]"
            >
              {{ item }}
            </button>
          </template>

          <button
            type="button"
            :disabled="currentPage >= totalPages"
            @click="goToPage(currentPage + 1)"
            class="px-4 py-2.5 rounded-xl text-sm font-bold border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 text-slate-700 dark:text-slate-200 hover:border-brand-500 hover:text-brand-600 dark:hover:text-brand-400 disabled:opacity-40 disabled:cursor-not-allowed disabled:hover:border-slate-200 dark:disabled:hover:border-slate-800 transition cursor-pointer"
          >
            Next →
          </button>
        </div>
      </nav>
    </section>
  </div>
</template>

<script setup lang="ts">
const { posts } = useBlogPosts()
const route = useRoute()
const router = useRouter()

const ITEMS_PER_PAGE = 12
const searchQuery = ref('')
const articlesSection = ref<HTMLElement | null>(null)

const parsePageParam = (val: unknown): number => {
  const num = Number(Array.isArray(val) ? val[0] : val)
  return Number.isInteger(num) && num >= 1 ? num : 1
}

const currentPage = ref<number>(parsePageParam(route.query.page))

const filteredPosts = computed(() => {
  if (!searchQuery.value.trim()) return posts
  const q = searchQuery.value.toLowerCase()
  return posts.filter(
    (p) =>
      p.title.toLowerCase().includes(q) ||
      p.excerpt.toLowerCase().includes(q) ||
      p.category.toLowerCase().includes(q)
  )
})

const totalPages = computed(() => Math.max(1, Math.ceil(filteredPosts.value.length / ITEMS_PER_PAGE)))

// إبقاء رقم الصفحة ضمن النطاق الصحيح عند تغير البحث أو الرابط
watch(searchQuery, () => {
  if (currentPage.value !== 1) {
    goToPage(1, false)
  }
})

watch(
  () => route.query.page,
  (val) => {
    const parsed = parsePageParam(val)
    currentPage.value = Math.min(parsed, totalPages.value)
  }
)

watch(totalPages, (maxPage) => {
  if (currentPage.value > maxPage) {
    currentPage.value = maxPage
  }
})

const paginatedPosts = computed(() => {
  const safePage = Math.min(currentPage.value, totalPages.value)
  const start = (safePage - 1) * ITEMS_PER_PAGE
  return filteredPosts.value.slice(start, start + ITEMS_PER_PAGE)
})

const rangeStart = computed(() => {
  if (filteredPosts.value.length === 0) return 0
  return (Math.min(currentPage.value, totalPages.value) - 1) * ITEMS_PER_PAGE + 1
})

const rangeEnd = computed(() => {
  return Math.min(Math.min(currentPage.value, totalPages.value) * ITEMS_PER_PAGE, filteredPosts.value.length)
})

const visiblePages = computed<(number | '...')[]>(() => {
  const total = totalPages.value
  const current = Math.min(currentPage.value, total)
  if (total <= 7) {
    return Array.from({ length: total }, (_, i) => i + 1)
  }
  const pages: (number | '...')[] = [1]
  if (current > 3) pages.push('...')
  const start = Math.max(2, current - 1)
  const end = Math.min(total - 1, current + 1)
  for (let p = start; p <= end; p++) {
    pages.push(p)
  }
  if (current < total - 2) pages.push('...')
  pages.push(total)
  return pages
})

const goToPage = (page: number, shouldScroll = true) => {
  const target = Math.max(1, Math.min(page, totalPages.value))
  currentPage.value = target
  const nextQuery = { ...route.query }
  if (target === 1) {
    delete nextQuery.page
  } else {
    nextQuery.page = String(target)
  }
  router.replace({ query: nextQuery })
  if (shouldScroll && import.meta.client) {
    articlesSection.value?.scrollIntoView({ behavior: 'smooth', block: 'start' })
  }
}

useSeoMeta({
  title: () =>
    currentPage.value > 1
      ? `Tax Insights & Financial Strategies – Page ${currentPage.value} | Beacon CPA's & Tax Consultants`
      : "Tax Insights, Bookkeeping & Financial Strategies | Beacon CPA's & Tax Consultants",
  description: "Expert guidance on small business bookkeeping, LLC & S-Corp tax planning, IRS audit representation, and strategic accounting by Beacon CPA's & Tax Consultants in Hallandale Beach, FL.",
  keywords: "business bookkeeping, small business tax planning, LLC S-Corp tax strategy, IRS tax laws, sales tax audit defense Florida, Beacon CPA's & Tax Consultants",
  ogTitle: "Tax Insights & Bookkeeping Strategies | Beacon CPA's & Tax Consultants",
  ogDescription: 'Expert guidance on business bookkeeping, year-end tax planning, IRS compliance, and strategic financial management.',
  ogImage: 'https://www.beaconcpa.net/images/year-end-tax-planning-2026.webp',
  ogType: 'website',
  twitterCard: 'summary_large_image'
})

useHead(() => {
  const links: { rel: string; href: string }[] = [
    {
      rel: 'canonical',
      href: currentPage.value > 1 ? `https://www.beaconcpa.net/blog?page=${currentPage.value}` : 'https://www.beaconcpa.net/blog'
    }
  ]
  if (currentPage.value > 1) {
    links.push({
      rel: 'prev',
      href: currentPage.value === 2 ? 'https://www.beaconcpa.net/blog' : `https://www.beaconcpa.net/blog?page=${currentPage.value - 1}`
    })
  }
  if (currentPage.value < totalPages.value) {
    links.push({
      rel: 'next',
      href: `https://www.beaconcpa.net/blog?page=${currentPage.value + 1}`
    })
  }
  return { link: links }
})
</script>
