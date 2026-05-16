<script setup lang="ts">
import { ArrowRight } from 'lucide-vue-next'
import type { Category } from '~/types/api'

defineProps<{ category: Category }>()
</script>

<template>
  <NuxtLink
    :to="`/categorie/${category.slug}`"
    class="group rounded-lg border border-slate-200 bg-white p-5 transition hover:border-energy/40 hover:shadow-soft"
  >
    <div class="flex items-start justify-between gap-4">
      <div>
        <h3 class="font-black text-night">{{ category.name }}</h3>
        <p class="mt-2 line-clamp-2 text-sm text-slate-600">{{ category.description }}</p>
      </div>
      <ArrowRight class="h-5 w-5 shrink-0 text-slate-400 transition group-hover:text-energy" aria-hidden="true" />
    </div>
  </NuxtLink>
</template>
