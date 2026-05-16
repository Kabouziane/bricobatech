<script setup lang="ts">
import type { Product } from '~/types/api'

const api = useApi()
const { data, pending } = await api.getPromos()
const products = computed<Product[]>(() => unwrapResults<Product>(data.value))

useSeoMeta({
  title: 'Promos matériaux et énergie verte',
  description: 'Promotions BricobaTech sur produits techniques, outillage, pompes à chaleur et rénovation.'
})
</script>

<template>
  <div class="container-page py-10">
    <Breadcrumbs :items="[{ label: 'Promos' }]" />
    <div class="mt-6">
      <h1 class="section-title">Promos en cours</h1>
      <p class="mt-2 text-slate-600">Prix TVAC de démonstration, sous réserve de disponibilité à Forest.</p>
    </div>
    <ProductGrid class="mt-8" :products="products" :pending="pending" />
  </div>
</template>
