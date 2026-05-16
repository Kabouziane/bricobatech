<script setup lang="ts">
import type { Paginated, Product } from '~/types/api'

const config = useRuntimeConfig()
const { data } = await useFetch<Paginated<Product>>('/products/', {
  baseURL: config.public.apiBase,
  query: { category: 'boilers-thermodynamiques' }
})
const products = computed<Product[]>(() => unwrapResults<Product>(data.value))

useSeoMeta({
  title: 'Boilers thermodynamiques',
  description: 'Boilers thermodynamiques muraux ou sur socle et accessoires de sécurité.'
})
</script>

<template>
  <div class="container-page py-10">
    <Breadcrumbs :items="[{ label: 'Boilers thermodynamiques' }]" />
    <h1 class="section-title mt-6">Boilers thermodynamiques</h1>
    <ProductGrid class="mt-8" :products="products" />
  </div>
</template>
