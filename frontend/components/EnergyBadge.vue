<script setup lang="ts">
import { Leaf, BadgeEuro } from 'lucide-vue-next'

defineProps<{
  green?: boolean
  grant?: boolean
}>()
</script>

<template>
  <div class="flex flex-wrap gap-2">
    <span
      v-if="green"
      class="inline-flex items-center gap-1 rounded-full bg-energy/10 px-2.5 py-1 text-xs font-semibold text-energy"
    >
      <Leaf class="h-3.5 w-3.5" aria-hidden="true" />
      Énergie verte
    </span>
    <span
      v-if="grant"
      class="inline-flex items-center gap-1 rounded-full bg-promo/40 px-2.5 py-1 text-xs font-semibold text-night"
    >
      <BadgeEuro class="h-3.5 w-3.5" aria-hidden="true" />
      Prime possible
    </span>
  </div>
</template>
