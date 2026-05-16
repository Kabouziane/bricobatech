<script setup lang="ts">
const model = defineModel<string>({ default: '' })
</script>

<template>
  <label class="inline-flex items-center gap-2 text-sm">
    <span class="font-semibold text-night">Trier</span>
    <select v-model="model" class="rounded-md border border-slate-200 bg-white px-3 py-2">
      <option value="">Pertinence</option>
      <option value="prix-asc">Prix croissant</option>
      <option value="prix-desc">Prix décroissant</option>
      <option value="nouveaute">Nouveauté</option>
      <option value="promo">Promo</option>
      <option value="mieux-notes">Mieux notés</option>
    </select>
  </label>
</template>
