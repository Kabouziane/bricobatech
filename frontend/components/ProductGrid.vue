<script setup lang="ts">
import type { Product } from '~/types/api'

defineProps<{
  products: Product[]
  pending?: boolean
}>()
</script>

<template>
  <div>
    <div v-if="pending" class="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
      <div v-for="index in 8" :key="index" class="h-96 animate-pulse rounded-lg bg-mist" />
    </div>
    <div v-else-if="products.length" class="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
      <ProductCard v-for="product in products" :key="product.id" :product="product" />
    </div>
    <div v-else class="rounded-lg border border-dashed border-slate-300 bg-mist p-10 text-center">
      <h3 class="text-lg font-bold text-night">Aucun produit trouvé</h3>
      <p class="mt-2 text-sm text-slate-600">
        Ajustez les filtres ou contactez BricobaTech Forest pour un conseil technique.
      </p>
    </div>
  </div>
</template>
