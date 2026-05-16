<script setup lang="ts">
import { CheckCircle2, ShoppingCart, Truck } from 'lucide-vue-next'
import type { Product } from '~/types/api'

const route = useRoute()
const api = useApi()
const cart = useCartStore()
const quantity = ref(1)
const { data: product } = await api.getProduct(String(route.params.slug))

const add = () => {
  if (product.value) cart.add(product.value, quantity.value)
}

useSeoMeta({
  title: () => product.value?.name || 'Produit',
  description: () => product.value?.short_description || 'Produit BricobaTech avec prix TVAC.'
})

useHead(() => ({
  script: product.value
    ? [
        {
          type: 'application/ld+json',
          children: JSON.stringify({
            '@context': 'https://schema.org',
            '@type': 'Product',
            name: product.value.name,
            sku: product.value.sku,
            brand: { '@type': 'Brand', name: product.value.brand.name },
            image: product.value.image,
            description: product.value.short_description,
            offers: {
              '@type': 'Offer',
              priceCurrency: 'EUR',
              price: product.value.price_incl_vat,
              availability:
                product.value.availability_status === 'out_of_stock'
                  ? 'https://schema.org/OutOfStock'
                  : 'https://schema.org/InStock'
            },
            aggregateRating: {
              '@type': 'AggregateRating',
              ratingValue: product.value.rating_average,
              reviewCount: product.value.review_count
            }
          })
        }
      ]
    : []
}))
</script>

<template>
  <div class="container-page py-10">
    <div v-if="product">
      <Breadcrumbs
        :items="[
          { label: product.category.name, to: `/categorie/${product.category.slug}` },
          { label: product.name }
        ]"
      />
      <div class="mt-8 grid gap-10 lg:grid-cols-[0.9fr_1.1fr]">
        <div class="rounded-lg bg-mist p-4">
          <img :src="product.image" :alt="product.name" class="aspect-square w-full rounded-md object-cover" />
        </div>
        <section>
          <p class="text-sm font-bold uppercase text-energy">{{ product.brand.name }} · {{ product.sku }}</p>
          <h1 class="mt-2 text-3xl font-black leading-tight text-night md:text-5xl">{{ product.name }}</h1>
          <p class="mt-4 text-lg text-slate-600">{{ product.short_description }}</p>
          <div class="mt-5 flex flex-wrap items-center gap-3">
            <AvailabilityBadge :status="product.availability_status" />
            <EnergyBadge :green="product.is_green_energy" :grant="product.is_grant_eligible" />
          </div>
          <div class="mt-5">
            <RatingStars :rating="product.rating_average" :count="product.review_count" />
          </div>
          <div class="mt-6 rounded-lg border border-slate-200 p-5">
            <PriceDisplay :price="product.price_incl_vat" :old-price="product.old_price_incl_vat" />
            <p class="mt-1 text-sm text-slate-500">Prix HT: {{ product.price_excl_vat }} € · TVA {{ product.vat_rate }}%</p>
            <div class="mt-5 flex flex-wrap items-center gap-3">
              <QuantitySelector v-model="quantity" />
              <button class="btn-primary" type="button" @click="add">
                <ShoppingCart class="h-4 w-4" aria-hidden="true" />
                Ajouter au panier
              </button>
            </div>
          </div>
          <div class="mt-5 grid gap-3 sm:grid-cols-2">
            <div class="rounded-lg bg-mist p-4">
              <CheckCircle2 class="h-5 w-5 text-energy" aria-hidden="true" />
              <p class="mt-2 font-bold text-night">Retrait magasin: {{ product.pickup_available ? 'oui' : 'non' }}</p>
            </div>
            <div class="rounded-lg bg-mist p-4">
              <Truck class="h-5 w-5 text-energy" aria-hidden="true" />
              <p class="mt-2 font-bold text-night">{{ product.delivery_delay }}</p>
            </div>
          </div>
        </section>
      </div>

      <section class="mt-12 grid gap-8 lg:grid-cols-[1fr_360px]">
        <div>
          <h2 class="text-2xl font-black text-night">Description</h2>
          <p class="mt-4 whitespace-pre-line leading-8 text-slate-700">{{ product.description }}</p>
        </div>
        <div class="rounded-lg border border-slate-200 p-5">
          <h2 class="font-black text-night">Caractéristiques techniques</h2>
          <dl class="mt-4 space-y-3 text-sm">
            <div v-for="(value, key) in product.technical_specs" :key="key" class="flex justify-between gap-4">
              <dt class="capitalize text-slate-500">{{ key }}</dt>
              <dd class="text-right font-semibold text-night">{{ value }}</dd>
            </div>
            <div class="flex justify-between gap-4"><dt class="text-slate-500">Poids</dt><dd class="font-semibold">{{ product.weight }}</dd></div>
            <div class="flex justify-between gap-4"><dt class="text-slate-500">Dimensions</dt><dd class="font-semibold">{{ product.dimensions }}</dd></div>
            <div class="flex justify-between gap-4"><dt class="text-slate-500">Garantie</dt><dd class="font-semibold">{{ product.warranty }}</dd></div>
          </dl>
        </div>
      </section>
    </div>
  </div>
</template>
