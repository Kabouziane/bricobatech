<script setup lang="ts">
import type { Category, Paginated, Product } from '~/types/api'

const route = useRoute()
const config = useRuntimeConfig()
const sort = ref('')
const filters = ref<Record<string, string | boolean>>({})

const categorySlug = computed(() => String(route.params.slug))
const query = computed(() => ({
  category: categorySlug.value,
  sort: sort.value || undefined,
  ...Object.fromEntries(Object.entries(filters.value).filter(([, value]) => value !== '' && value !== false))
}))

const { data: categoryData } = await useFetch<Category>(`/categories/${categorySlug.value}/`, {
  baseURL: config.public.apiBase
})
const { data, pending } = await useFetch<Paginated<Product>>('/products/', {
  baseURL: config.public.apiBase,
  query
})

const products = computed<Product[]>(() => unwrapResults<Product>(data.value))

useSeoMeta({
  title: () => categoryData.value?.name || 'Catégorie',
  description: () => categoryData.value?.description || 'Produits BricobaTech disponibles à Forest.'
})
</script>

<template>
  <div class="container-page py-10">
    <Breadcrumbs :items="[{ label: 'Catégories', to: '/categories' }, { label: categoryData?.name || 'Catégorie' }]" />
    <div class="mt-6 flex flex-col justify-between gap-4 md:flex-row md:items-end">
      <div>
        <h1 class="section-title">{{ categoryData?.name || 'Catégorie' }}</h1>
        <p class="mt-2 max-w-3xl text-slate-600">{{ categoryData?.description }}</p>
      </div>
      <ProductSort v-model="sort" />
    </div>
    <div class="mt-8 grid gap-6 lg:grid-cols-[260px_1fr]">
      <ProductFilters @change="filters = $event" />
      <div>
        <ProductGrid :products="products" :pending="pending" />
        <Pagination :count="data?.count" />
      </div>
    </div>
  </div>
</template>
