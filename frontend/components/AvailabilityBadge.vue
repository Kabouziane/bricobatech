<script setup lang="ts">
const props = defineProps<{ status: string }>()

const labels: Record<string, string> = {
  in_stock: 'En stock',
  low_stock: 'Stock faible',
  out_of_stock: 'Rupture',
  on_order: 'Sur commande'
}

const classes: Record<string, string> = {
  in_stock: 'bg-emerald-50 text-energy ring-emerald-200',
  low_stock: 'bg-amber-50 text-amber-700 ring-amber-200',
  out_of_stock: 'bg-rose-50 text-rose-700 ring-rose-200',
  on_order: 'bg-sky-50 text-sky-700 ring-sky-200'
}
</script>

<template>
  <span
    class="inline-flex items-center rounded-full px-2.5 py-1 text-xs font-semibold ring-1"
    :class="classes[props.status] || classes.in_stock"
  >
    {{ labels[props.status] || props.status }}
  </span>
</template>
