<script setup lang="ts">
import type { Paginated, Product } from '~/types/api'

const config = useRuntimeConfig()
const { data } = await useFetch<Paginated<Product>>('/products/', {
  baseURL: config.public.apiBase,
  query: { category: 'pompes-a-chaleur' }
})
const products = computed<Product[]>(() => unwrapResults<Product>(data.value))

useSeoMeta({
  title: 'Pompes à chaleur',
  description: 'Pompes à chaleur air/eau, air/air et accessoires chez BricobaTech Forest.'
})
</script>

<template>
  <div class="container-page py-10">
    <Breadcrumbs :items="[{ label: 'Pompes à chaleur' }]" />
    <h1 class="section-title mt-6">Pompes à chaleur</h1>
    <p class="mt-2 max-w-3xl text-slate-600">Air/eau, air/air, ballons tampons, supports et régulation.</p>
    <ProductGrid class="mt-8" :products="products" />
  </div>
</template>
