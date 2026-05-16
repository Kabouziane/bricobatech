<script setup lang="ts">
import type { Paginated, Product } from '~/types/api'

const config = useRuntimeConfig()
const { data } = await useFetch<Paginated<Product>>('/products/', {
  baseURL: config.public.apiBase,
  query: { category: 'chaudieres' }
})
const products = computed<Product[]>(() => unwrapResults<Product>(data.value))

useSeoMeta({
  title: 'Chaudières',
  description: 'Chaudières gaz condensation, électriques et accessoires de raccordement.'
})
</script>

<template>
  <div class="container-page py-10">
    <Breadcrumbs :items="[{ label: 'Chaudières' }]" />
    <h1 class="section-title mt-6">Chaudières</h1>
    <ProductGrid class="mt-8" :products="products" />
  </div>
</template>
