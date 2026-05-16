<script setup lang="ts">
import { ChevronDown } from 'lucide-vue-next'
import type { Category } from '~/types/api'

const { getCategories } = useApi()
const { data } = await getCategories()
const categories = computed<Category[]>(() =>
  unwrapResults<Category>(data.value).filter((category) => !category.parent).slice(0, 18)
)
</script>

<template>
  <nav class="border-t border-slate-200 bg-white">
    <div class="container-page">
      <div class="flex gap-1 overflow-x-auto py-2">
        <NuxtLink
          v-for="category in categories"
          :key="category.id"
          :to="`/categorie/${category.slug}`"
          class="inline-flex shrink-0 items-center gap-1 rounded-md px-3 py-2 text-sm font-semibold text-night transition hover:bg-mist hover:text-energy"
        >
          {{ category.name }}
          <ChevronDown v-if="category.children?.length" class="h-3.5 w-3.5" aria-hidden="true" />
        </NuxtLink>
      </div>
    </div>
  </nav>
</template>
