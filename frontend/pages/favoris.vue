<script setup lang="ts">
useSeoMeta({ title: 'Favoris', description: 'Produits favoris BricobaTech.' })
</script>

<template>
  <div class="container-page py-10">
    <Breadcrumbs :items="[{ label: 'Favoris' }]" />
    <h1 class="section-title mt-6">Favoris</h1>
    <p class="mt-6 rounded-lg bg-mist p-8 text-slate-600">
      Les favoris sont préparés pour le MVP. La persistance sera branchée au compte client dans une prochaine itération.
    </p>
  </div>
</template>
