<script setup lang="ts">
defineProps<{
  items: { label: string; to?: string }[]
}>()
</script>

<template>
  <nav class="text-sm text-slate-500" aria-label="Fil d’Ariane">
    <ol class="flex flex-wrap items-center gap-2">
      <li><NuxtLink class="hover:text-energy" to="/">Accueil</NuxtLink></li>
      <li v-for="item in items" :key="item.label" class="flex items-center gap-2">
        <span>/</span>
        <NuxtLink v-if="item.to" class="hover:text-energy" :to="item.to">{{ item.label }}</NuxtLink>
        <span v-else class="font-semibold text-night">{{ item.label }}</span>
      </li>
    </ol>
  </nav>
</template>
