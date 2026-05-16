<script setup lang="ts">
const props = defineProps<{
  price: string | number
  oldPrice?: string | number | null
}>()

const format = (value: string | number) =>
  new Intl.NumberFormat('fr-BE', { style: 'currency', currency: 'EUR' }).format(Number(value))
</script>

<template>
  <div class="flex flex-wrap items-baseline gap-2">
    <span class="text-xl font-extrabold text-night">{{ format(props.price) }}</span>
    <span v-if="props.oldPrice" class="text-sm text-slate-500 line-through">
      {{ format(props.oldPrice) }}
    </span>
    <span class="text-xs text-slate-500">TVAC</span>
  </div>
</template>
