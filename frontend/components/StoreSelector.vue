<script setup lang="ts">
import { MapPin } from 'lucide-vue-next'
</script>

<template>
  <NuxtLink
    to="/magasin"
    class="inline-flex items-center gap-2 rounded-md border border-slate-200 bg-white px-3 py-2 text-left text-sm text-night transition hover:border-energy"
  >
    <MapPin class="h-4 w-4 text-energy" aria-hidden="true" />
    <span class="hidden leading-tight sm:block">
      <span class="block text-xs text-slate-500">Magasin</span>
      <span class="font-bold">BricobaTech Forest</span>
    </span>
  </NuxtLink>
</template>
