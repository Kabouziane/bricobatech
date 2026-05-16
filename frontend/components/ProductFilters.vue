<script setup lang="ts">
const emit = defineEmits<{
  change: [filters: Record<string, string | boolean>]
}>()

const filters = reactive({
  promo: false,
  green_energy: false,
  prime: false,
  retrait: false,
  livraison: false,
  availability: ''
})

watch(
  filters,
  () => {
    emit('change', { ...filters })
  },
  { deep: true }
)
</script>

<template>
  <aside class="rounded-lg border border-slate-200 bg-white p-4">
    <h2 class="font-bold text-night">Filtres</h2>
    <div class="mt-4 space-y-3 text-sm">
      <label class="flex items-center gap-2">
        <input v-model="filters.promo" class="h-4 w-4 accent-energy" type="checkbox" />
        Promo
      </label>
      <label class="flex items-center gap-2">
        <input v-model="filters.green_energy" class="h-4 w-4 accent-energy" type="checkbox" />
        Énergie verte
      </label>
      <label class="flex items-center gap-2">
        <input v-model="filters.prime" class="h-4 w-4 accent-energy" type="checkbox" />
        Éligible prime
      </label>
      <label class="flex items-center gap-2">
        <input v-model="filters.retrait" class="h-4 w-4 accent-energy" type="checkbox" />
        Retrait Forest
      </label>
      <label class="flex items-center gap-2">
        <input v-model="filters.livraison" class="h-4 w-4 accent-energy" type="checkbox" />
        Livraison
      </label>
      <label class="block">
        <span class="font-semibold">Disponibilité</span>
        <select v-model="filters.availability" class="mt-2 w-full rounded-md border border-slate-200 p-2">
          <option value="">Toutes</option>
          <option value="in_stock">En stock</option>
          <option value="low_stock">Stock faible</option>
          <option value="on_order">Sur commande</option>
        </select>
      </label>
    </div>
  </aside>
</template>
