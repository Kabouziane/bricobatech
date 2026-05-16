<script setup lang="ts">
import { Heart, ShoppingCart } from 'lucide-vue-next'
import type { Product } from '~/types/api'

const props = defineProps<{ product: Product }>()
const cart = useCartStore()
</script>

<template>
  <article
    class="group flex h-full flex-col overflow-hidden rounded-lg border border-slate-200 bg-white transition hover:border-energy/40 hover:shadow-soft"
  >
    <NuxtLink :to="`/produit/${props.product.slug}`" class="relative block bg-mist">
      <img
        :src="props.product.image || 'https://placehold.co/640x640/F5F7F8/12324A?text=BricobaTech'"
        :alt="props.product.name"
        class="aspect-square w-full object-cover transition group-hover:scale-[1.02]"
        loading="lazy"
      />
      <span
        v-if="props.product.discount_percent"
        class="absolute left-3 top-3 rounded-md bg-promo px-2 py-1 text-xs font-extrabold text-night"
      >
        -{{ props.product.discount_percent }}%
      </span>
      <button
        class="absolute right-3 top-3 grid h-9 w-9 place-items-center rounded-full bg-white text-night shadow-sm transition hover:text-energy"
        type="button"
        title="Ajouter aux favoris"
      >
        <Heart class="h-4 w-4" aria-hidden="true" />
      </button>
    </NuxtLink>

    <div class="flex flex-1 flex-col gap-3 p-4">
      <div>
        <p class="text-xs font-semibold uppercase text-slate-500">{{ props.product.brand.name }}</p>
        <NuxtLink :to="`/produit/${props.product.slug}`" class="mt-1 block">
          <h3 class="line-clamp-2 min-h-12 text-base font-bold leading-6 text-night">
            {{ props.product.name }}
          </h3>
        </NuxtLink>
      </div>
      <p class="line-clamp-2 text-sm text-slate-600">{{ props.product.short_description }}</p>
      <EnergyBadge :green="props.product.is_green_energy" :grant="props.product.is_grant_eligible" />
      <RatingStars :rating="props.product.rating_average" :count="props.product.review_count" />
      <AvailabilityBadge :status="props.product.availability_status" />
      <div class="mt-auto space-y-3">
        <PriceDisplay :price="props.product.price_incl_vat" :old-price="props.product.old_price_incl_vat" />
        <button
          class="btn-primary w-full"
          type="button"
          :disabled="props.product.availability_status === 'out_of_stock'"
          @click="cart.add(props.product)"
        >
          <ShoppingCart class="h-4 w-4" aria-hidden="true" />
          Ajouter
        </button>
      </div>
    </div>
  </article>
</template>
