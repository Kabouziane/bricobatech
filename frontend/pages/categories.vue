<script setup lang="ts">
import type { Category } from '~/types/api'

const api = useApi()
const { data } = await api.getCategories()
const categories = computed<Category[]>(() => unwrapResults<Category>(data.value).filter((category) => !category.parent))

useSeoMeta({
  title: 'Catégories',
  description: 'Toutes les catégories BricobaTech: matériaux, outillage, plomberie, chauffage, pompes à chaleur et énergie verte.'
})
</script>

<template>
  <div class="container-page py-10">
    <Breadcrumbs :items="[{ label: 'Catégories' }]" />
    <h1 class="section-title mt-6">Catégories</h1>
    <div class="mt-8 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
      <CategoryCard v-for="category in categories" :key="category.id" :category="category" />
    </div>
  </div>
</template>
