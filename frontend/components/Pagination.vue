<script setup lang="ts">
defineProps<{
  count?: number
  page?: number
}>()
</script>

<template>
  <div v-if="count && count > 12" class="mt-8 flex items-center justify-center gap-2">
    <button class="btn-secondary" type="button">Précédent</button>
    <span class="rounded-md bg-mist px-3 py-2 text-sm font-bold text-night">Page {{ page || 1 }}</span>
    <button class="btn-secondary" type="button">Suivant</button>
  </div>
</template>
