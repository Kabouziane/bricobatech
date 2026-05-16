<script setup lang="ts">
import { CreditCard, Home, Truck, Wrench, BadgeEuro } from 'lucide-vue-next'
import type { BlogPost, Category, Product, StoreInfo } from '~/types/api'

const api = useApi()
const [{ data: featuredData }, { data: promoData }, { data: greenData }, { data: categoriesData }, { data: storeData }, { data: blogData }] =
  await Promise.all([
    api.getFeatured(),
    api.getPromos(),
    api.getGreenEnergy(),
    api.getCategories(),
    api.getStore(),
    api.getBlog()
  ])

const featured = computed<Product[]>(() => unwrapResults<Product>(featuredData.value).slice(0, 8))
const promos = computed<Product[]>(() => unwrapResults<Product>(promoData.value).slice(0, 4))
const green = computed<Product[]>(() => unwrapResults<Product>(greenData.value).slice(0, 4))
const categories = computed<Category[]>(() =>
  unwrapResults<Category>(categoriesData.value)
    .filter((category) => !category.parent)
    .slice(0, 8)
)
const posts = computed<BlogPost[]>(() => unwrapResults<BlogPost>(blogData.value).slice(0, 3))
const store = computed<StoreInfo | null>(() => storeData.value || null)

useSeoMeta({
  title: 'BricobaTech Forest - Matériaux, outillage et énergie verte',
  description:
    'Boutique belge à Forest pour matériaux de construction, bricolage, pompes à chaleur, boilers thermodynamiques, plomberie et solutions durables.',
  ogTitle: 'BricobaTech Forest',
  ogDescription: 'Matériaux, outillage et énergie verte avec retrait magasin à Forest.',
  ogType: 'website'
})

useHead({
  script: [
    {
      type: 'application/ld+json',
      children: JSON.stringify({
        '@context': 'https://schema.org',
        '@type': 'HardwareStore',
        name: 'BricobaTech Forest',
        url: 'https://bricobatech.be',
        email: 'contact@bricobatech.be',
        telephone: '+32 2 000 00 00',
        address: {
          '@type': 'PostalAddress',
          streetAddress: 'Chaussée de Bruxelles 123',
          postalCode: '1190',
          addressLocality: 'Forest',
          addressCountry: 'BE'
        }
      })
    }
  ]
})
</script>

<template>
  <div>
    <HeroPromo />
    <div class="space-y-14 py-12">
      <PromoBanner />

      <section class="container-page">
        <div class="mb-6 flex items-end justify-between gap-4">
          <div>
            <h2 class="section-title">Promos en cours</h2>
            <p class="mt-2 text-slate-600">Offres techniques avec prix TVAC et disponibilité magasin.</p>
          </div>
          <NuxtLink class="btn-secondary hidden sm:inline-flex" to="/promos">Tout voir</NuxtLink>
        </div>
        <ProductGrid :products="promos" />
      </section>

      <section class="container-page">
        <div class="mb-6">
          <h2 class="section-title">Articles vedettes</h2>
          <p class="mt-2 text-slate-600">Une sélection utile pour chantier, rénovation et installations HVAC.</p>
        </div>
        <ProductGrid :products="featured" />
      </section>

      <section class="bg-mist py-12">
        <div class="container-page">
          <div class="mb-6 flex flex-col justify-between gap-3 md:flex-row md:items-end">
            <div>
              <h2 class="section-title">Spécial énergie verte</h2>
              <p class="mt-2 text-slate-600">Pompes à chaleur, isolation, ventilation et accessoires basse consommation.</p>
            </div>
            <NuxtLink class="btn-primary" to="/energie-verte">Explorer</NuxtLink>
          </div>
          <ProductGrid :products="green" />
        </div>
      </section>

      <section class="container-page">
        <h2 class="section-title">Nos catégories</h2>
        <div class="mt-6 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
          <CategoryCard v-for="category in categories" :key="category.id" :category="category" />
        </div>
      </section>

      <section class="container-page grid gap-6 lg:grid-cols-[1fr_380px]">
        <div>
          <h2 class="section-title">Conseils & guides</h2>
          <div class="mt-6 grid gap-4 md:grid-cols-3">
            <BlogCard v-for="post in posts" :key="post.id" :post="post" />
          </div>
        </div>
        <StoreInfoCard :store="store" />
      </section>

      <section class="container-page">
        <div class="grid gap-4 md:grid-cols-5">
          <div class="rounded-lg bg-mist p-4">
            <Home class="h-6 w-6 text-energy" aria-hidden="true" />
            <h3 class="mt-3 font-black text-night">Retrait à Forest</h3>
          </div>
          <div class="rounded-lg bg-mist p-4">
            <Truck class="h-6 w-6 text-energy" aria-hidden="true" />
            <h3 class="mt-3 font-black text-night">Livraison à domicile</h3>
          </div>
          <div class="rounded-lg bg-mist p-4">
            <Wrench class="h-6 w-6 text-energy" aria-hidden="true" />
            <h3 class="mt-3 font-black text-night">Conseils techniques</h3>
          </div>
          <div class="rounded-lg bg-mist p-4">
            <CreditCard class="h-6 w-6 text-energy" aria-hidden="true" />
            <h3 class="mt-3 font-black text-night">Paiement sécurisé</h3>
          </div>
          <div class="rounded-lg bg-mist p-4">
            <BadgeEuro class="h-6 w-6 text-energy" aria-hidden="true" />
            <h3 class="mt-3 font-black text-night">Primes signalées</h3>
          </div>
        </div>
      </section>
    </div>
    <NewsletterSignup />
  </div>
</template>
