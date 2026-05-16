<script setup lang="ts">
import type { Product } from '~/types/api'

const route = useRoute()
const q = computed(() => String(route.query.q || ''))
const api = useApi()
const { data, pending } = await api.search(q.value)
const products = computed<Product[]>(() => data.value?.results ?? [])

useSeoMeta({
  title: () => `Recherche ${q.value}`,
  description: 'Résultats de recherche BricobaTech.'
})
</script>

<template>
  <div class="container-page py-10">
    <Breadcrumbs :items="[{ label: 'Recherche' }]" />
    <h1 class="section-title mt-6">Recherche</h1>
    <p class="mt-2 text-slate-600">Résultats pour “{{ q }}”.</p>
    <ProductGrid class="mt-8" :products="products" :pending="pending" />
  </div>
</template>
