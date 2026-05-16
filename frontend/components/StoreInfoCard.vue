<script setup lang="ts">
import { Clock, MapPinned, Phone } from 'lucide-vue-next'
import type { StoreInfo } from '~/types/api'

defineProps<{ store?: StoreInfo | null }>()
</script>

<template>
  <section class="rounded-lg border border-slate-200 bg-white p-6 shadow-soft">
    <h2 class="text-xl font-black text-night">{{ store?.name || 'BricobaTech Forest' }}</h2>
    <div class="mt-4 space-y-4 text-sm text-slate-700">
      <p class="flex gap-3">
        <MapPinned class="h-5 w-5 shrink-0 text-energy" aria-hidden="true" />
        <span>{{ store?.address || 'Chaussée de Bruxelles 123' }}, {{ store?.postal_code || '1190' }} {{ store?.city || 'Forest' }}</span>
      </p>
      <p class="flex gap-3">
        <Phone class="h-5 w-5 shrink-0 text-energy" aria-hidden="true" />
        <span>{{ store?.phone || '+32 2 000 00 00' }}</span>
      </p>
      <div class="flex gap-3">
        <Clock class="h-5 w-5 shrink-0 text-energy" aria-hidden="true" />
        <dl class="grid flex-1 grid-cols-2 gap-1">
          <template v-for="(value, key) in store?.opening_hours || {}" :key="key">
            <dt class="capitalize">{{ key }}</dt>
            <dd class="font-semibold text-night">{{ value }}</dd>
          </template>
        </dl>
      </div>
    </div>
    <div class="mt-5 flex flex-wrap gap-3">
      <a class="btn-primary" href="https://www.google.com/maps" rel="noopener" target="_blank">Itinéraire</a>
      <NuxtLink class="btn-secondary" to="/checkout">Retrait magasin</NuxtLink>
    </div>
  </section>
</template>
